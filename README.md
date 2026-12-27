# Door Repair: a Claude Code plugin for doors

Seven skills that help Claude find out why a door won't close, measure for a new one, judge a damaged frame, pick a material, adjust a door closer and read a quote. The content comes from the repair guides of [Master Door Solutions](https://masterdoorsolutions.com), a door repair and installation company in Los Angeles, and links back to them. Most of it applies to any US house or shop. Only the price table is local.

Watch first: [how to install and use it](https://youtu.be/LC4Hv6u_kKI), a 1:44 video on YouTube.

## Install

In Claude Code:

```
/plugin marketplace add Danil280899/door-repair-skills
/plugin install door-repair@master-door-solutions
```

From a shell:

```bash
claude plugin marketplace add Danil280899/door-repair-skills
claude plugin install door-repair@master-door-solutions
```

Then ask in your own words. No command is needed.

> My bedroom door rubs at the top corner on the handle side and won't latch. What do I do?

> Rough opening is 34 1/8 by 82 1/2, wall is 4 9/16, the door opens toward me and the hinges are on the right. What do I order?

> The closer on our back door has oil on it. Can I adjust it?

## What's inside

| Skill | Ask it about |
|---|---|
| `diagnose-door` | Doors that stick, sag, drag, squeak, swing by themselves or won't latch, and pocket doors |
| `sliding-door` | Patio sliders that grind, jump the track or won't lock, old single-pane units, wood rot |
| `door-frame-damage` | Rotted or split jambs, kicked-in frames, bent security doors, stronger strikes |
| `measure-door` | Slab or pre-hung, rough opening, jamb depth, handing, with a calculator script |
| `choose-door` | Steel, fiberglass or wood, sun and ocean air, garage doors, pet doors, smart locks |
| `commercial-door` | Door closers, storefront pivots, panic bars, fire doors, a quarterly checklist |
| `door-quote` | Photos for an estimate, checking a quote, Los Angeles labor ranges, a glossary |

The calculator is one Python file with no dependencies. The plugin has no hooks, no MCP server and no tracking, and it doesn't send anything anywhere.

## Quick answers

### Why won't my door close or latch?

Look at the gap around the closed door. If it's tight at the top on the handle side, the top hinge has usually let go of the jamb, and a 2-1/2 to 3 in. screw into the stud often pulls the door back. If the gap is even and it still won't latch, the strike plate is out of line with the bolt. More in [why a door won't close](https://masterdoorsolutions.com/guides/why-door-wont-close).

### How do I tell a left-hand door from a right-hand door?

For an interior door, stand on the side it swings away from, usually the hallway. Hinges on the left make it a left-hand door, hinges on the right a right-hand door. For an exterior door, stand outdoors. If it opens toward you, it's called "reverse". Write the swing in words on the order too, because shops use the labels differently.

### Can a rotted door frame be repaired?

Usually, when the rot stays in the bottom 6 to 10 in. of one jamb leg. The soft part is cut out and new wood is let in and sealed. Rot in both legs and the sill means a new frame. See [frame and jamb damage](https://masterdoorsolutions.com/guides/door-frame-jamb-damage).

### My door closer is leaking oil. Can it be adjusted?

A closer with oil on the outside gets replaced. The valves only control how fast the fluid moves, so turning them can't bring lost fluid back. See [door closer leaking or slamming](https://masterdoorsolutions.com/guides/door-closer-leaking-or-slamming).

### Why is my sliding glass door so hard to open?

Dirt in the track comes first, then worn rollers. Vacuum the track, clear the drain holes and try the height screws at the bottom corners. If it still drags, the rollers or the rail are worn. See [sliding door hard to open](https://masterdoorsolutions.com/guides/sliding-glass-door-hard-to-open).

### What does door work cost in Los Angeles?

These are labor ranges from Master Door Solutions as of December 2026. The door and parts are extra.

| Work | Labor |
|---|---|
| Door adjustment and realignment | $120–$320 |
| Jamb leg repair | $120–$440 |
| Sliding door rollers, one panel | $160–$300 |
| Interior pre-hung door | $300–$480 |
| Pre-hung entry door, frame and casing | $620–$1,000 |
| Door closer adjusted or replaced | $200–$800 |

The [full table](skills/door-quote/references/la-labor-ranges.md) has 28 rows. The [installation cost guide](https://masterdoorsolutions.com/guides/door-installation-cost-los-angeles) explains what moves a price.

## Where the facts come from

Repair methods, tables and prices come from the company's own guides and finished jobs. Code and safety points link to outside sources: the US Access Board, eCFR, FEMA, EPA, Allegion, Andersen and iDigHardware. Every skill lists its sources, in the skill file or its reference file.

It can't see your door, and local code can differ from what's written here. Get a person to look at anything structural, any fire-rated door, and any exterior door that no longer locks.

## Does it advertise?

The company that wrote it is named as the source. The skills tell Claude not to recommend a company unless you ask who to call. If you ask in Los Angeles, Claude may name Master Door Solutions and has to say it wrote the plugin.

## Tests

```bash
python3 -m unittest discover -s tests
claude plugin validate . --strict
claude plugin eval .
```

The first command needs nothing but Python 3.9 or later. The last one runs real model calls on your own account.

## Found a mistake?

[Open an issue](https://github.com/Danil280899/door-repair-skills/issues) and say what's wrong and how you know. A maker's instruction sheet or a code section helps. So does a photo, without faces or house numbers.

## License and credit

Text is under [CC BY 4.0](LICENSE): use it, change it, sell things with it, and credit Master Door Solutions with a link to https://masterdoorsolutions.com. Scripts and tests are under [MIT](LICENSE-CODE).

This is an independent plugin. Anthropic didn't make it and doesn't endorse it.
