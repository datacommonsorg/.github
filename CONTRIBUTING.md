# Contributing to Data Commons

Thank you for your interest in Data Commons. This guide explains how to contribute, how we review contributions, and what you can expect from the Data Commons team. It applies to all repositories in the [datacommonsorg GitHub organization](https://github.com/datacommonsorg).

[Data Commons](https://datacommons.org/) brings together public data from many sources so people can explore and compare statistics across places, topics, and time. The same open source software also lets organizations run their own instance using the [Data Commons Platform (DCP)](https://docs.datacommons.org/dcp/).

You don't need to write code to contribute. If you've spotted a number that looks wrong, have a dataset to share, or found a better way to explain how something works, we'd like to hear from you.

The Data Commons team maintains the project. **We aim to acknowledge and classify new issues and pull requests within one business day.** [Review times](#what-happens-next) depend on the change.

## Where should I start?

| What you'd like to do | How to get started |
| --- | --- |
| Get help using Data Commons or running DCP | Check the [documentation](https://docs.datacommons.org/) or email [support@datacommons.org](mailto:support@datacommons.org). |
| Share a dataset or host your own data | [Decide where your data belongs](#i-have-data-to-share). |
| Report a data issue, a bug, or a missing feature | [Open an issue](#open-an-issue). An example helps, even if you don't know the cause. |
| Improve a guide, share a tutorial, or fix a small bug | [Send a pull request](#send-a-pull-request). No separate issue is needed for a focused fix. |
| Build a tool, extend an API, or add a data import | [Discuss the idea first](#propose-a-significant-change). |

**Found a possible security vulnerability?** Follow our [private reporting instructions](https://github.com/datacommonsorg/.github/blob/main/SECURITY.md). Don't open a public issue or pull request. Never include credentials, personal information, or private data in public posts, logs, or screenshots.

## I have data to share

**To suggest a dataset for datacommons.org**, choose [Data issue or request](https://github.com/datacommonsorg/datacommons/issues/new/choose). Tell us who publishes it, what it covers, and how people could use it. Link to the public source and terms of use if available, rather than uploading files.

> Our agency publishes annual air quality measurements for every district in the state, starting in 2010. We'd like researchers to compare them with population trends.

You don't need to write an importer or run DCP. We'll consider the source, coverage, [licensing terms](https://github.com/datacommonsorg/data/blob/master/LICENSING_POLICY.md), and how to keep the data current. We can't commit to publishing every suggested dataset.

**To host your own data or restrict access**, [run your own DCP instance](https://docs.datacommons.org/dcp/). You can use your data alongside public Data Commons data while managing the deployment and deciding who has access. You don't need to share your data with the public project.

## Open an issue

We use GitHub Issues for public discussions about bugs, data, features, and proposed designs.

1. Search [existing issues](https://github.com/search?q=org%3Adatacommonsorg&type=issues) and [pull requests](https://github.com/search?q=org%3Adatacommonsorg&type=pullrequests). If you find a match, add new information to that thread.
2. Use the affected repository's **Issues** tab. If you're unsure or the problem spans repositories, [start here](https://github.com/datacommonsorg/datacommons/issues). Please file only once. We'll find the right reviewer.
3. Choose the closest template and give your issue a descriptive title. Share what you know:

   - **Data issue or request:** For an unexpected value, share the chart or query, place, date, and expected value. Link the source you're comparing it with if you can.
   - **Bug report:** Include steps to reproduce the problem, what you expected, and what happened instead. Tell us whether you used datacommons.org or your own instance, including the DCP version if known.
   - **Feature request or feedback:** Describe your goal, what's getting in the way, and what a good result would look like. A solution is optional.

## Propose a significant change

Start with an issue for any significant change. For core architecture changes, public API extensions, large tools, new data pipelines, or extensions to the shared data model (schema), **we require a design proposal before implementation**. Use the **Design proposal** template or add the proposal to an existing issue. Wait for maintainer agreement before writing code.

A short request for comments (RFC) can answer these questions:

- Who needs this change? What would they be able to do? Give an example.
- What's in scope, what's out, and why won't existing options work?
- How would you test and maintain it? What changes for existing users? For a data import, include the source, license, and update plan.

### How we decide what to accept

We consider how well the change fits Data Commons, who else would benefit, and whether we can maintain it. We may decline changes that duplicate existing features, break compatibility without a migration path, or cost more to maintain than their benefit warrants. We can't publish data we don't have permission to redistribute.

We'll explain our decision publicly. For example, an export format based on one organization's internal codes might work better as a separate tool using our API. If we suggest an experiment, we'll agree up front on what would justify including it in the project.

If the idea fits, we'll clarify whether we plan to build it or would welcome a contribution from you. Design approval doesn't guarantee a merge.

## Send a pull request

A pull request (PR) lets maintainers review a change you've made. For example, you can correct a confusing installation step in the [documentation repository](https://github.com/datacommonsorg/docsite) or fix a bug in the [Python client](https://github.com/datacommonsorg/api-python).

1. **Check the repository's instructions.** Follow its setup, testing, and style guidance, along with the [Google style guides](https://google.github.io/styleguide/). Fork the repository, create a branch, and keep the PR focused on one change.
2. **Test the change.** Add or update tests for changed behavior. Run the relevant checks for that repository. For example, the [DCP contribution guide](https://github.com/datacommonsorg/datacommons/blob/main/CONTRIBUTING.md) uses `uv run ruff check` and `uv run pytest`. Update docs and examples when APIs, command-line options, or user workflows change.
3. **Use the PR template.** Explain what changes and why, who is affected, and how to verify it. Include the exact commands you ran and results, or reproducible manual steps. Say what you couldn't test. For visual changes, include before and after screenshots. For changes that are hard to undo, explain the risks, migration, and recovery steps.
4. **Link related work.** Include the agreed design when required. Use `Fixes #123` if merging the PR resolves that issue, or `Related to #123` if there's more work to do.
5. **Check your [Google Contributor License Agreement](https://cla.developers.google.com/).** You or your employer must have one on file for a PR. You generally only need to sign once. Code contributions are licensed under the repository's [Apache 2.0 license](https://github.com/datacommonsorg/datacommons/blob/main/LICENSE). Third-party datasets have separate licensing requirements.

## What happens next?

In our first reply, we'll explain the next step or ask for any missing information. We choose the review type for you.

All PRs require review, including those from team members. Only designated Data Commons maintainers can approve and merge PRs. The table lists the required reviewers and our targets for **first feedback** once a proposal or PR is ready for review.

| Contribution type | Reviewers | Target |
| --- | --- | --- |
| 1. Bug fix or cleanup | Maintainer | 3 business days |
| 2. Feature enhancement | Maintainer and technical expert, plus product or UX review for changes to the interface or user flow | 3 business days for engineering only, 8 with product or UX review |
| 3. Core architecture or public API extension | Maintainer, technical expert, and product reviewer | 12 business days |
| 4. Data ingestion | Maintainer, data expert, and product reviewer | 10 business days |
| 5. Schema extension | Schema governance lead, technical lead, and product reviewer | 10 business days |

These targets are for feedback, not a fix, merge, or release date. Design and implementation reviews are separate. If you're waiting on us, please follow up in the same thread. If we've asked for information and haven't heard back in 30 days, we may close the thread. You can reply with the missing details and ask us to reopen it.

Please follow [Google's Open Source Community Guidelines](https://opensource.google/conduct/) in all project interactions.
