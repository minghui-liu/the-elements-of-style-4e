# The Elements of Style · Fourth Edition

An agent skill for writing clear English, with particular attention to scientific claims. It helps an editor cut filler while preserving uncertainty, terminology, citations, and LaTeX.

Inspired by [obra/the-elements-of-style](https://github.com/obra/the-elements-of-style). The [editing guide](skills/writing-clearly-and-concisely/SKILL.md) follows the fourth edition by William Strunk Jr. and E. B. White. The book is not included.

## Install in Codex

From your project root, run these commands with a fresh destination.

```sh
git clone https://github.com/minghui-liu/the-elements-of-style-4e.git
mkdir -p .agents/skills
ln -s ../../the-elements-of-style-4e/skills/writing-clearly-and-concisely .agents/skills/writing-clearly-and-concisely
```

Start a new session and try this prompt.

> $writing-clearly-and-concisely Revise this abstract for a systems conference. Keep every citation and numerical result. Explain any change that affects the strength of a claim.

## Install in Claude Code

Choose one [Claude Code skill location](https://code.claude.com/docs/en/skills). These commands work on macOS and Linux. Keep the clone in place so the link can find the skill and any private references you import later.

### All projects on this machine

```sh
git clone https://github.com/minghui-liu/the-elements-of-style-4e.git "$HOME/the-elements-of-style-4e"
mkdir -p "$HOME/.claude/skills"
ln -s "$HOME/the-elements-of-style-4e/skills/writing-clearly-and-concisely" "$HOME/.claude/skills/"
```

### Current project only

Run these commands from the project root. Skip the clone if you already installed the Codex skill here.

```sh
git clone https://github.com/minghui-liu/the-elements-of-style-4e.git
mkdir -p .claude/skills
ln -s ../../the-elements-of-style-4e/skills/writing-clearly-and-concisely .claude/skills/
```

### Try it

Start Claude Code in your project and enter this command with a paragraph to edit.

> /writing-clearly-and-concisely Tighten this paragraph without changing the strength of the claim. “It is important to note that caching may explain the observed drop in latency.”

## Optional private reference

The skill works without a PDF. The importer accepts a personal copy of the 82-page fourth edition Acrobat Web Capture PDF. Run it from the cloned repository with Python 3.10 or later.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install pdfplumber==0.11.9
.venv/bin/python import_book.py "/path/to/your-copy.pdf"
```

The importer creates a page-marked Markdown file and twelve local reference files. It preserves extracted line order. Check the PDF for scan errors, wrapped headings, and examples that originally appeared side by side. Git ignores the PDF and generated text. Keep these files private.
