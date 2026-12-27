# Day-1 project: add yourself to the lab website

Welcome to the Singh Lab! Your first project is to add yourself to the
[team page](https://singhlab.cc/people.html#team). It takes under an hour, and
it walks you through the same GitHub workflow we use for research code:
fork → branch → commit → pull request → review → merge.

You'll add two files and edit nothing else:

| File | What it is |
| --- | --- |
| `_members/firstname-lastname.md` | Your name, program, links and a short bio |
| `assets/people/firstname-lastname.jpg` | Your photo |

The team page is built from these files automatically, so you never edit
`people.html` yourself, and several people can add themselves at once without
getting in each other's way.

## 1. Get set up

1. Make a [GitHub account](https://github.com/signup) if you don't have one.
   Use a username you'd be happy to put on a CV.
2. [Install git](https://git-scm.com/downloads) and
   [set up an SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
   (or use [GitHub Desktop](https://desktop.github.com/) if you prefer).

## 2. Fork and clone

1. Go to <https://github.com/singhlabunc/labwebsite> and click **Fork**.
   This makes your own copy under your account.
2. Clone your fork and make a branch:

   ```bash
   git clone git@github.com:YOUR-USERNAME/labwebsite.git
   cd labwebsite
   git checkout -b add-firstname-lastname
   ```

## 3. Add your files

1. Copy the template:

   ```bash
   cp _members/TEMPLATE.md _members/firstname-lastname.md
   ```

2. Open your copy and fill it in:
   - **Delete the `published: false` line**, or you won't appear.
   - `group`: usually `Undergraduate researchers`.
   - `program`: e.g. `Computer Science, Class of 2028`.
   - `joined`: e.g. `Spring 2027`.
   - Links are optional; delete the lines you don't use. `github` is just
     your username, the others are full URLs.
   - Below the second `---`, write 1–3 sentences about yourself. Plain text
     is fine; [Markdown](https://www.markdownguide.org/basic-syntax/) works too.
3. Add your photo as `assets/people/firstname-lastname.jpg`:
   - A clear, friendly headshot. It's shown as a circle, so center your face.
   - Square-ish, at least 400×400 pixels, under 300 KB.
   - To shrink one on a Mac: open it in Preview → Tools → Adjust Size → set
     width to 600 → File → Export as JPEG with quality around the middle.

## 4. Check your work

```bash
python3 scripts/check_members.py
```

This catches the common mistakes (missing fields, a misspelled photo path, a
photo that's too big). Fix anything it reports.

Optional: preview the whole site on your computer with
[Jekyll](https://jekyllrb.com/docs/installation/):

```bash
gem install --user-install jekyll
jekyll serve
# then open http://localhost:4000/people.html#team
```

## 5. Commit, push and open a pull request

```bash
git add _members/firstname-lastname.md assets/people/firstname-lastname.jpg
git commit -m "Add Firstname Lastname to the team page"
git push -u origin add-firstname-lastname
```

GitHub will print a link to open a pull request; or go to your fork on
GitHub and click **Contribute → Open pull request**. Fill in the checklist.

On the pull request page, the **Check team page** check runs automatically.

- A red ✗ means something needs fixing. Click **Details** to see what. Fix it
  locally, commit and push again; the pull request updates by itself.
- When it's green, click **Details → Summary** and download **site-preview**.
  Unzip it and open `people.html` in your browser to see your entry.

Sat will review it, may leave comments, and will merge it. A few minutes later
you're live at <https://singhlab.cc/people.html#team>. 🎉

## Updating your entry later

Same steps: sync your fork (**Sync fork** button on GitHub), `git pull`,
make a new branch, edit your files, and open a new pull request.

## Stuck?

That's normal on day one. Ask in the lab Slack, and paste the exact error
message you're seeing.
