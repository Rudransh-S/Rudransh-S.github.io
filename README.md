# Rudransh-S.github.io

Personal academic site for Rudransh Singh at [rudransh-s.github.io](https://rudransh-s.github.io/). Static HTML is checked into docs/. No runtime server, package manager or database is required.

## Preview and build

From the repository root, run `quarto preview` and open the URL printed in the terminal. Stop with Ctrl+C. Quarto runs `python3 build.py --preview` to assemble the site in `_site/`. Restart preview after changing JSON, Markdown or media if the browser does not refresh.

To inspect the exact GitHub Pages output after a build, serve `docs/` with Python 3. Opening the HTML directly from Finder will break site-root asset paths.

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Open [the local homepage](http://127.0.0.1:8765/). Stop with Ctrl+C. To update the preview, use Python 3.10+ and [Quarto CLI](https://quarto.org/) 1.7.31 on PATH in a second terminal.

```sh
quarto --version
python3 build.py
python3 check.py
```

Refresh the browser after rebuilding. The Python wrapper stages the QMD templates, Markdown and JSON in a temporary directory, runs Quarto there and copies the resulting pages into docs/. The wrapper uses _render.yml inside the temporary directory so the preview hook does not call itself. The check script verifies local references, project counts, navigation, headings and sitemap entries.

## Personal information and presentation

- Edit content/profile.json for name, affiliation, introduction, description and optional beyond paragraph. Set beyond to an empty string to hide it. The main image is docs/assets/profile/rudransh.jpg. Replace it with an optimised portrait about 720 px wide or update photo to the new site-root path. Keep the original Profilephoto1.jpg and both historic docs photos.
- In content/social.json enter a plain email address or leave email empty. Update LinkedIn and GitHub with full URLs. Put a public PDF at docs/assets/documents/cv.pdf and rebuild. Email and CV stay visible as muted labels until their destinations are available. The active CV link opens in a new tab.
- Edit content/education.json for degree, dates, CGPA and rank. Use null to hide either mark.
- Edit interests.json for research paragraphs. List updates.json newest first with month and year followed by the description. Entries after five expand on demand. The experience and achievements files are archived and no longer displayed.
- Edit :root in styles.css for colours and typography. Local Figtree and Fraunces variable fonts include their OFL licenses under docs/assets/fonts/. The favicon is docs/assets/favicon.svg. The shared document shell is page.html. The homepage and catalogue start in index.qmd and project.qmd. Shared components and section order live in build.py.

## Add or change a project

Create content/projects/my-robot.md. Its filename is the default ID and URL slug. Start with a valid JSON object followed by a blank line and optional Markdown. This example is hidden until ready.

```markdown
{
  "title": "My robot",
  "summary": "A short description of the project.",
  "order": 10,
  "featured": false,
  "featured_order": 4,
  "published": false,
  "categories": ["Robotics"],
  "technologies": ["ROS 2"]
}

## Overview

Describe the motivation here.
```

Only title and summary are required. Optional keys include slug, organisation, date and status. Keep slugs unique and use lowercase letters, digits and hyphens. Use dates like "November – December 2026", "December 2026" or "2026". Ranges use an en dash and sort by their end month. Both project lists sort newest first, with undated items last. Lower order or featured_order numbers break ties. Set published to true or omit it to include the page at /projects/my-robot/. Set featured to true for the homepage. Rebuild after edits. Hiding or removing a project removes its generated detail page on rebuild. Its files and Git history remain public if committed.

Use Markdown headings as needed for the problem, individual contributions, technical approach, challenges, results, tables and future work. See drone-swarm.md. Omit sections without verified information.

## Media

Create directories as needed under docs/assets/. Use projects/SLUG/ for web photographs, GIFs, CAD renders, diagrams and plots, organisations/ for logos, documents/ for reports and videos/ for small compressed demonstrations. Use web paths beginning with /assets/. The following optional JSON fields illustrate the format. Add only files or links that exist.

```json
{
  "thumbnail": "/assets/projects/my-robot/thumb.jpg",
  "cover": {"src":"/assets/projects/my-robot/robot.jpg","alt":"Side view of the robot"},
  "links": {"Report":"/assets/documents/report.pdf","GitHub":"https://github.com/OWNER/REPO"},
  "gallery": [
    {"src":"/assets/projects/my-robot/plot.png","alt":"Tracking error over time","caption":"Tracking trial"},
    {"src":"/assets/videos/demo.mp4","video":true,"caption":"Navigation demonstration"}
  ]
}
```

Cover and gallery images link to full size. Use a Video or Paper entry in links for hosted material. For a hosted player use a trusted provider’s responsive iframe embed with a descriptive title and lazy loading in the Markdown body. Supply captions or a transcript for spoken video. Optimise media before committing.

## Deployment and recovery

Keep the existing GitHub Pages source and repository. After review and explicit approval, commit the sources and rebuilt docs/ together, then merge into main and push through the usual workflow. Confirm Pages still serves main /docs in repository settings and check the live homepage and a nested project URL. No CI change is needed. The old /project.html forwards to /projects/. The original site is preserved in commit e297b40. For an independent recovery copy use git worktree add --detach ../rudransh-original e297b40.
