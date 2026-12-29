# 001: No framework for the website

Date: 29 December 2026

## The question

Should the website use a framework such as React, or plain HTML, CSS and JavaScript?

## The decision

Plain HTML, CSS and JavaScript. No framework and no build step.

## Why

- Farmers open the page on a phone with a weak connection. Less code means a faster page.
- I want to understand every line. A framework hides the parts I want to learn.
- One page with a few moving parts does not need a framework.

## What we give up

- Ready-made parts. We build our own buttons, cards and menus.
- If the app grows to many screens that share a lot of state, we look at this decision again.
