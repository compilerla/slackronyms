# Slackronyms Docs

## Introduction

This is the documentation site for [`compilerla/slackronyms`](https://github.com/compilerla/slackronyms), an open-source Slack app to help teams keep track of acronyms and other abbreviations.

## Usage

When added to your workspace, Slackronyms provides a `/define` command that is used to both ouput and set definitions for a term, depending on the way the command is formatted.

### `/define <term>`

Outputs a definition for the given term as a public message in the current channel. The output does not reveal the identity of the person who requested it.

![example output from running the command /define TDQ](img/define-output-example.png)

### `/define <term>: <definition>`

Appending a colon and a definition to a basic `/define <term>` command will set the definition for that term.

![example output from running the command /define CDT: California Department of Technology](img/define-set-example.png)
