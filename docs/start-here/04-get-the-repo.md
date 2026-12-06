# 4. Get the project files

This project lives on a website called GitHub, which is where open-source projects are stored. You need to get a copy of the files onto your own computer. There are two ways. Pick one.

- **The download way** is the simplest. You download a zip file and unzip it, the same as any other download. No new tools, nothing to learn. **If you are unsure, use this one.**
- **The `git` way** uses a tool called `git` to copy the project. It is one command, and `git` can keep a history of every change to your files. It is optional, and updates to the kit work the same either way. You can run this whole project perfectly well without it.

Both leave you with the same folder of files. The rest of the guide works either way.

> **The project page.** Both ways start from the project's page on GitHub:
> [https://github.com/bahamaej/10x-operator](https://github.com/bahamaej/10x-operator)
> If you found this project at a different web address, use that address instead. The steps are the same.

---

## Option A: Download (the simple way)

1. Open the project page in your web browser:
   [https://github.com/bahamaej/10x-operator](https://github.com/bahamaej/10x-operator)

2. Find the green button labeled **`Code`** (it has a `< >` symbol on it) near the top of the list of files. Click it. A small menu drops down.

3. In that menu, click **Download ZIP**. Your browser downloads a file, usually into your `Downloads` folder. It is named something like `10x-operator-main.zip`.

4. Unzip it:
   - **macOS:** double-click the zip file in Finder. It unzips next to itself into a folder.
   - **Windows:** right-click the zip file in File Explorer, choose **Extract All**, then click **Extract**.

5. You now have a folder named something like `10x-operator-main`. Move it somewhere you will remember, like your `Documents` folder. This folder is the project. Remember where you put it. You need its location in step 5.

That is it. Skip to "Find your folder's location" below.

---

## Option B: Use git (optional)

If you would rather use `git`, here is the one command. Skip this whole section if you used Option A.

1. Check whether `git` is already installed. Open your terminal (step 2 shows how) and type:

   ```
   git --version
   ```

   If you see a version number, `git` is installed; continue to step 3 below. If you see "command not found" (Windows says the command "is not recognized"), install it from [https://git-scm.com/downloads](https://git-scm.com/downloads), then come back. On Windows, after installing, close the terminal and open a new one, or it will not find `git`. (On macOS, typing `git --version` may pop up a window offering to install developer tools; click install and wait.)

2. Move into the folder where you want the project to live. For example, to put it in your `Documents` folder:

   ```
   cd Documents
   ```

3. Copy the project down with this command:

   ```
   git clone https://github.com/bahamaej/10x-operator.git
   ```

   This creates a folder named `10x-operator` inside wherever you are, with all the project files in it. The word "clone" just means "make a copy on my computer."

4. Move into it:

   ```
   cd 10x-operator
   ```

   You are now inside the project folder in your terminal. Go to **[step 5](05-first-session.md)**; you can skip its part on opening the terminal in the folder, because you are already there.

---

## Find your folder's location

If you used **Option A (download)**, you need to know the folder's location so you can point the terminal at it in step 5. Two easy ways:

- **macOS:** open the folder in Finder, then type `cd` and a space in Terminal and drag the folder onto the Terminal window, or right-click the folder, hold the `Option` key, and choose "Copy as Pathname." Either gives you the exact location to use in step 5.
- **Windows:** open the folder in File Explorer, click once in the address bar at the top, and it shows the full location as text you can copy.

You do not have to memorize the path. Step 5 shows you a trick that fills it in for you.

## If something went wrong

- **You cannot find the green Code button.** GitHub changes its layout sometimes. Look for any button labeled **Code** near the top of the list of files. The **Download ZIP** option is inside it.
- **You cannot find the downloaded zip.** Check your browser's downloads list (usually `Ctrl`+`J` on Windows, or the download icon in the browser toolbar). It is almost always in the `Downloads` folder.
- **`git clone` says "command not found" (or, on Windows, "is not recognized").** `git` is not installed, or on Windows you have not yet opened a new terminal since installing it. Use Option A instead, or install `git` from [https://git-scm.com/downloads](https://git-scm.com/downloads).
- **You unzipped it and see a folder inside a folder with the same name.** That is normal. The real project files (`AGENTS.md`, `CLAUDE.md`, `README.md` and the rest) are in the inner folder. Use that inner folder in step 5.

Once you have the project folder on your computer, go to **[step 5: Your first session](05-first-session.md)**.
