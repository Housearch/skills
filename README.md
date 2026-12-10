# Housearch 3D Tours

Planning a 3D tour for a property listing? This agent skill helps you prepare the rooms, capture the property with your phone, and share the finished tour with buyers or renters. [Explore a sample apartment](https://housearch3d.com/d3-embedded/housearch3d-player/3519cb46-20ef-4547-91f8-d5f907e817f7)

## Install

```sh
npx skills add Housearch/skills --skill housearch-3d-tours
```

## Try it

- “I'm photographing a two-bedroom apartment for rent tomorrow. How should I prepare it for a 3D tour on my iPhone?”
- “I uploaded a capture on my phone. Where can I find it on my laptop?”
- “My tour is ready. Help me write a short message with the viewing link for a buyer.”

Ready to capture? Open [Housearch 3D](https://housearch.com/3d/) for the app and a walkthrough.

## Store packages

Edit the skill in `skills/housearch-3d-tours/SKILL.md`, then run `python3 scripts/build_store_packages.py` and commit the resulting files. The [SkillsDirectory skill](distributions/skillsdirectory/housearch-3d-tours), [Tessl skill](distributions/tessl/housearch-3d-tours), [ClawHub skill](distributions/clawhub/housearch-3d-tours), and [Claude plugin](plugins/housearch-3d) use the same instructions. Submit the plugin folder from this repository in the Claude directory portal. The standalone skill installs using the command above.

Housearch entry links identify the distribution using `skills_sh`, `skillsdirectory`, `tessl`, `clawhub`, or `claude_directory`. Landing and workspace links use `utm_source`; mobile app links use the AppsFlyer media source (`pid`). These values identify the package that supplied the link. Attributing a finished tour also requires the service to associate a capture with that source.
