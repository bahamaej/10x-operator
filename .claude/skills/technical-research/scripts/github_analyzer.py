#!/usr/bin/env python3
"""
GitHub Repository Analyzer
--------------------------
Fetches repository metadata from GitHub API for technical research.
Read-only operations only - no write access required.

Usage:
    python3 github_analyzer.py --repo owner/repo-name
    python3 github_analyzer.py --repo owner/repo-name --output json
    python3 github_analyzer.py --url https://github.com/owner/repo-name

Environment:
    GITHUB_TOKEN (optional): Personal access token for higher rate limits
                             Without token: 60 requests/hour
                             With token: 5,000 requests/hour
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from typing import Dict, Any, Optional
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def parse_repo_identifier(identifier: str) -> tuple[str, str]:
    """Extract owner and repo from URL or owner/repo format."""
    # Handle full URLs
    url_pattern = r'github\.com/([^/]+)/([^/]+?)(?:\.git)?(?:/|$)'
    match = re.search(url_pattern, identifier)
    if match:
        return match.group(1), match.group(2)

    # Handle owner/repo format
    if '/' in identifier:
        parts = identifier.split('/')
        if len(parts) >= 2:
            return parts[0], parts[1]

    raise ValueError(f"Cannot parse repository identifier: {identifier}")


def github_api_request(endpoint: str, token: Optional[str] = None) -> Dict[str, Any]:
    """Make a request to GitHub API."""
    url = f"https://api.github.com{endpoint}"
    headers = {
        'Accept': 'application/vnd.github.v3+json',
        'User-Agent': '10x-operator-technical-research'
    }
    if token:
        headers['Authorization'] = f'token {token}'

    request = Request(url, headers=headers)

    try:
        with urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode('utf-8'))
    except HTTPError as e:
        if e.code == 404:
            raise ValueError(f"Repository not found: {endpoint}")
        elif e.code == 403:
            raise ValueError("Rate limit exceeded. Set GITHUB_TOKEN for higher limits.")
        else:
            raise ValueError(f"GitHub API error: {e.code} - {e.reason}")
    except URLError as e:
        raise ValueError(f"Network error: {e.reason}")


def fetch_repo_data(owner: str, repo: str, token: Optional[str] = None) -> Dict[str, Any]:
    """Fetch comprehensive repository data."""

    # Basic repo info
    repo_data = github_api_request(f"/repos/{owner}/{repo}", token)

    # Recent commits (last 30)
    try:
        commits = github_api_request(f"/repos/{owner}/{repo}/commits?per_page=30", token)
        recent_commits = commits[:30] if isinstance(commits, list) else []
    except:
        recent_commits = []

    # Contributors (top 10)
    try:
        contributors = github_api_request(f"/repos/{owner}/{repo}/contributors?per_page=10", token)
        top_contributors = contributors[:10] if isinstance(contributors, list) else []
    except:
        top_contributors = []

    # Releases (last 10)
    try:
        releases = github_api_request(f"/repos/{owner}/{repo}/releases?per_page=10", token)
        recent_releases = releases[:10] if isinstance(releases, list) else []
    except:
        recent_releases = []

    # Languages
    try:
        languages = github_api_request(f"/repos/{owner}/{repo}/languages", token)
    except:
        languages = {}

    # Security advisories (if available)
    try:
        # This endpoint requires authentication for some repos
        advisories = github_api_request(f"/repos/{owner}/{repo}/security-advisories", token)
        security_advisories = advisories if isinstance(advisories, list) else []
    except:
        security_advisories = []

    # Open issues count by label (security-related)
    try:
        security_issues = github_api_request(
            f"/repos/{owner}/{repo}/issues?labels=security,vulnerability&state=open&per_page=5",
            token
        )
        open_security_issues = security_issues if isinstance(security_issues, list) else []
    except:
        open_security_issues = []

    return {
        'repo': repo_data,
        'commits': recent_commits,
        'contributors': top_contributors,
        'releases': recent_releases,
        'languages': languages,
        'security_advisories': security_advisories,
        'open_security_issues': open_security_issues
    }


def analyze_repo(data: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze repository data and produce structured assessment."""
    repo = data['repo']
    commits = data['commits']
    contributors = data['contributors']
    releases = data['releases']
    languages = data['languages']

    now = datetime.now(timezone.utc)

    # Parse dates
    created_at = datetime.fromisoformat(repo['created_at'].replace('Z', '+00:00'))
    updated_at = datetime.fromisoformat(repo['updated_at'].replace('Z', '+00:00'))
    pushed_at = datetime.fromisoformat(repo['pushed_at'].replace('Z', '+00:00')) if repo.get('pushed_at') else None

    # Last commit date
    last_commit_date = None
    if commits:
        commit_date_str = commits[0].get('commit', {}).get('committer', {}).get('date')
        if commit_date_str:
            last_commit_date = datetime.fromisoformat(commit_date_str.replace('Z', '+00:00'))

    # Days since last activity
    days_since_commit = (now - last_commit_date).days if last_commit_date else None
    days_since_push = (now - pushed_at).days if pushed_at else None

    # Maintenance status assessment
    if days_since_commit is not None:
        if days_since_commit < 30:
            maintenance_status = "active"
        elif days_since_commit < 90:
            maintenance_status = "maintained"
        elif days_since_commit < 365:
            maintenance_status = "slow"
        else:
            maintenance_status = "stale"
    else:
        maintenance_status = "unknown"

    # Release frequency
    release_frequency = "none"
    if releases:
        first_release_date = datetime.fromisoformat(releases[-1]['published_at'].replace('Z', '+00:00'))
        last_release_date = datetime.fromisoformat(releases[0]['published_at'].replace('Z', '+00:00'))
        days_span = (last_release_date - first_release_date).days
        if days_span > 0 and len(releases) > 1:
            avg_days_between = days_span / (len(releases) - 1)
            if avg_days_between < 14:
                release_frequency = "frequent"
            elif avg_days_between < 60:
                release_frequency = "regular"
            elif avg_days_between < 180:
                release_frequency = "occasional"
            else:
                release_frequency = "rare"
        elif len(releases) == 1:
            release_frequency = "single"

    # Language breakdown
    total_bytes = sum(languages.values()) if languages else 0
    language_breakdown = {}
    if total_bytes > 0:
        for lang, bytes_count in sorted(languages.items(), key=lambda x: -x[1]):
            percentage = round((bytes_count / total_bytes) * 100, 1)
            if percentage >= 1:  # Only show languages >= 1%
                language_breakdown[lang] = percentage

    # Security assessment
    security_signals = {
        'has_security_policy': repo.get('security_and_analysis', {}).get('secret_scanning', {}).get('status') == 'enabled',
        'known_advisories': len(data['security_advisories']),
        'open_security_issues': len(data['open_security_issues']),
        'archived': repo.get('archived', False),
        'disabled': repo.get('disabled', False)
    }

    return {
        'metadata': {
            'name': repo['name'],
            'full_name': repo['full_name'],
            'description': repo.get('description'),
            'url': repo['html_url'],
            'homepage': repo.get('homepage'),
            'topics': repo.get('topics', []),
            'license': repo.get('license', {}).get('spdx_id') if repo.get('license') else None,
            'license_name': repo.get('license', {}).get('name') if repo.get('license') else None,
            'created_at': repo['created_at'],
            'default_branch': repo.get('default_branch', 'main')
        },
        'popularity': {
            'stars': repo.get('stargazers_count', 0),
            'forks': repo.get('forks_count', 0),
            'watchers': repo.get('watchers_count', 0),
            'open_issues': repo.get('open_issues_count', 0),
            'subscribers': repo.get('subscribers_count', 0)
        },
        'activity': {
            'last_commit': last_commit_date.isoformat() if last_commit_date else None,
            'last_push': pushed_at.isoformat() if pushed_at else None,
            'days_since_commit': days_since_commit,
            'days_since_push': days_since_push,
            'maintenance_status': maintenance_status,
            'commits_last_30': len(commits)
        },
        'contributors': {
            'total_contributors': len(contributors),
            'top_contributors': [
                {
                    'login': c['login'],
                    'contributions': c['contributions']
                }
                for c in contributors[:5]
            ]
        },
        'releases': {
            'total_releases': len(releases),
            'release_frequency': release_frequency,
            'latest_release': {
                'tag': releases[0]['tag_name'],
                'name': releases[0].get('name'),
                'published_at': releases[0]['published_at'],
                'prerelease': releases[0].get('prerelease', False)
            } if releases else None
        },
        'languages': language_breakdown,
        'security': security_signals,
        'analysis_date': now.isoformat()
    }


def format_markdown(analysis: Dict[str, Any]) -> str:
    """Format analysis as markdown report section."""
    meta = analysis['metadata']
    pop = analysis['popularity']
    act = analysis['activity']
    contrib = analysis['contributors']
    rel = analysis['releases']
    sec = analysis['security']

    # Maintenance status emoji
    status_emoji = {
        'active': '🟢',
        'maintained': '🟡',
        'slow': '🟠',
        'stale': '🔴',
        'unknown': '⚪'
    }

    lines = [
        f"## Repository Analysis: {meta['full_name']}",
        "",
        f"**URL:** {meta['url']}",
        f"**Description:** {meta['description'] or 'No description'}",
        f"**License:** {meta['license_name'] or 'Not specified'} ({meta['license'] or 'Unknown'})",
        "",
        "### Popularity Metrics",
        f"| Metric | Value |",
        f"|--------|-------|",
        f"| Stars | {pop['stars']:,} |",
        f"| Forks | {pop['forks']:,} |",
        f"| Watchers | {pop['watchers']:,} |",
        f"| Open Issues | {pop['open_issues']:,} |",
        "",
        "### Activity & Maintenance",
        f"| Metric | Value |",
        f"|--------|-------|",
        f"| Status | {status_emoji.get(act['maintenance_status'], '⚪')} {act['maintenance_status'].title()} |",
        f"| Last Commit | {act['last_commit'][:10] if act['last_commit'] else 'Unknown'} ({act['days_since_commit']} days ago) |",
        f"| Commits (30 days) | {act['commits_last_30']} |",
        f"| Release Frequency | {rel['release_frequency'].title()} |",
        f"| Latest Release | {rel['latest_release']['tag'] if rel['latest_release'] else 'None'} |",
        "",
        "### Contributors",
        f"- **Total:** {contrib['total_contributors']} contributors",
    ]

    if contrib['top_contributors']:
        lines.append("- **Top contributors:**")
        for c in contrib['top_contributors'][:3]:
            lines.append(f"  - {c['login']} ({c['contributions']} commits)")

    lines.extend([
        "",
        "### Languages",
    ])

    if analysis['languages']:
        for lang, pct in list(analysis['languages'].items())[:5]:
            lines.append(f"- {lang}: {pct}%")
    else:
        lines.append("- No language data available")

    lines.extend([
        "",
        "### Security Signals",
        f"- Archived: {'Yes ⚠️' if sec['archived'] else 'No'}",
        f"- Known Advisories: {sec['known_advisories']}",
        f"- Open Security Issues: {sec['open_security_issues']}",
    ])

    if meta['topics']:
        lines.extend([
            "",
            "### Topics/Tags",
            ", ".join(f"`{t}`" for t in meta['topics'][:10])
        ])

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description='Analyze GitHub repository for technical research',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python3 github_analyzer.py --repo thedotmack/claude-mem
    python3 github_analyzer.py --url https://github.com/anthropics/claude-code
    python3 github_analyzer.py --repo owner/repo --output json
        """
    )
    parser.add_argument('--repo', '-r', help='Repository in owner/repo format')
    parser.add_argument('--url', '-u', help='Full GitHub URL')
    parser.add_argument('--output', '-o', choices=['json', 'markdown', 'summary'],
                        default='summary', help='Output format (default: summary)')

    args = parser.parse_args()

    # Get repo identifier
    if args.url:
        identifier = args.url
    elif args.repo:
        identifier = args.repo
    else:
        parser.error("Either --repo or --url is required")
        return 1

    # Parse identifier
    try:
        owner, repo = parse_repo_identifier(identifier)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    # Get token from environment
    token = os.environ.get('GITHUB_TOKEN')

    # Fetch and analyze
    try:
        print(f"Fetching data for {owner}/{repo}...", file=sys.stderr)
        data = fetch_repo_data(owner, repo, token)
        analysis = analyze_repo(data)

        if args.output == 'json':
            print(json.dumps(analysis, indent=2))
        elif args.output == 'markdown':
            print(format_markdown(analysis))
        else:  # summary
            meta = analysis['metadata']
            pop = analysis['popularity']
            act = analysis['activity']
            rel = analysis['releases']

            print(f"\n📦 {meta['full_name']}")
            print(f"   {meta['description'] or 'No description'}")
            print(f"\n   ⭐ {pop['stars']:,} stars | 🍴 {pop['forks']:,} forks | 📋 {pop['open_issues']:,} issues")
            print(f"   📅 Last commit: {act['days_since_commit']} days ago ({act['maintenance_status']})")
            print(f"   📜 License: {meta['license'] or 'Not specified'}")
            if rel['latest_release']:
                print(f"   🏷️  Latest: {rel['latest_release']['tag']}")
            print(f"\n   🔗 {meta['url']}")

        return 0

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
