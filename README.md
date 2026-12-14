# Wormhole bug bounty submissions

This repository receives reports from the Wormhole bug bounty program. It accepts no pull requests. GitHub Issues in this repo may be used to publicly document previous findings - it is advisable to cross reference your submission with the open issues in this and all other relevant repositories before submitting. Re-reporting public issues may result in the forefeiture of your deposit.

The `known_issues.log` file also contains a list of hashes, where each hash corresponds to a known issue. This list may include issues that we do not want to disclose publicly as GitHub Issues. In the event a bug is reported that corresponds to one of these known issue hashes, it is possible to verify the existence of the issue with the `verify_issue.py` script. The Wormhole security team will provide instructions like the following: `python verify_issue.py --line '[bug description]' --salt [32 byte salt] --log known_issues.log`. In these cases your deposit will be refunded.

**To report a vulnerability, use the bug bounty portal: https://bounty.wormhole.com.**

The portal turns each report into a draft security advisory in this repository. Drafts are private: only the Wormhole Foundation security team and the researcher who filed the report can see them. This repository is public only because GitHub offers security advisories on public repositories alone.

Do not post vulnerability details anywhere public, including issues, discussions or pull requests here or in other Wormhole repositories.

The program terms, scope and rewards are on the portal: https://bounty.wormhole.com/terms.html.
