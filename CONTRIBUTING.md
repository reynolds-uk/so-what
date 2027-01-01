# Helping with So What?

Thank you for looking. The most useful thing you can do is run it on a real deck and tell me what happened.

## Tell me how it went

[Open an issue](https://github.com/reynolds-uk/so-what/issues/new?template=i-ran-it.md). Say which assistant you used, what kind of deck it was, and what it got right or wrong. A sentence each is plenty. Nothing confidential, please: describe the slide, don't paste it.

The reports I most want:

- it changed a number, a name or a date
- it invented a point, a source or an owner
- it marked a good slide as a problem, or cut something that mattered
- it broke the file or the template

Each of those becomes a test.

## Suggest a change

The instructions are one file, [SO-WHAT.md](SO-WHAT.md). For anything bigger than a typo, open an issue first so we can agree what the change should be. Then send a pull request.

What makes a change easy to accept:

- **One change per pull request.**
- **Plain English.** Short sentences, no jargon, UK spelling. The instructions are read by people as well as by assistants.
- **From real use.** Say what happened on which kind of deck. I'll take a change from one real deck over a good idea nobody has tried.
- **Shorter, if possible.** The file is meant to be read in five minutes. A change that adds a rule should say which existing line it replaces, or why none can go.
- **The five rules stay.** It invents nothing, changes no number, cuts nothing in secret, leaves good slides alone, and the deck stays the person's.

After changing `SO-WHAT.md`:

1. Run `python3 tests/build.py`. It copies the text into the skill, the website and the zip.
2. Run `python3 tests/test_repo.py`. It needs nothing installed, and python-pptx if you want the example deck checked.
3. Run it cold on `tests/decks/tills.pptx` and `tests/decks/warehouse.pptx`, in an assistant that has not seen this repo, and say in the pull request what it did. [tests/README.md](tests/README.md) says what to look for.

## Licence

So What? is [CC BY 4.0](LICENSE). By sending a change, you agree it's shared under the same licence, credited as part of *So What?*. Changes to the script in `skills/so-what/scripts` are shared under its [Apache 2.0 licence](skills/so-what/scripts/LICENSE).
