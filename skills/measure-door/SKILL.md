---
name: measure-door
description: Measure a door or opening and turn the numbers into an order that fits. Use when someone is buying or replacing a door and asks about size, slab or pre-hung, rough opening, jamb depth, backset, left-hand or right-hand, inswing or outswing, whether an opening is square, or how much can be trimmed off a door. Includes a calculator script.
allowed-tools: Bash(python3 "${CLAUDE_SKILL_DIR}/scripts/door_order.py" *)
---

# Measure a door and order the right one

Two mistakes cause most returns: measuring the wrong thing, and ordering the wrong hand. Settle slab or pre-hung first, because it decides what gets measured.

## 1. Slab or pre-hung

Choose a **slab** (door only) when the frame passes all four checks:

1. The jamb is firm at the bottom of both legs.
2. The hinge jamb is plumb on a level.
3. The two diagonals differ by no more than about 1/4 in.
4. The hinge screws still have sound wood to hold.

Choose a **pre-hung** unit (door, hinges and frame together) when a check fails badly, or when the size, swing or hinge side is changing.

## 2. Take the measurements

Take every width at the top, middle and bottom, and every height at the left, middle and right. Use the smallest.

**Slab: measure the old door**

- width, height, thickness (usually 1-3/8 in. interior, 1-3/4 in. exterior)
- top of the door to the top of each hinge, hinge size, corner shape
- bottom of the door to the center of the handle hole
- backset: door edge to the center of that hole, nearly always 2-3/8 or 2-3/4 in.
- which way the latch edge is bevelled

**Pre-hung: measure the opening, with the casing off one side**

- rough opening width and height, stud to stud and floor to header
- both diagonals
- wall thickness. Interior wall: finished face to finished face. Exterior wall: ask the door maker where the frame stops. Many frames stop at the sheathing, so stucco or siding isn't counted. Common jambs are 4-9/16 in. (2x4 wall, 1/2 in. drywall) and 6-9/16 in. (2x6 wall). Old plaster often needs a jamb extension.
- finished floor height, including flooring that isn't laid yet

The usual rough opening is the door size plus about 2 in. in width and 2 to 2-1/2 in. in height. The door maker's sheet overrides that.

## 3. Work out the hand

**Interior pre-hung doors** are only left or right hand. Stand on the side the door swings away from. Hinges on your left mean left hand (LH), on your right, right hand (RH). That side is usually the hallway, but for a closet or bathroom that opens into the hall it's the inside.

**Exterior doors:** stand outdoors and use this table. Commercial hardware uses the same table from the key side.

| From outside | Opens away from you | Opens toward you |
|---|---|---|
| Hinges on the left | Left hand (LH) | Left hand reverse (LHR) |
| Hinges on the right | Right hand (RH) | Right hand reverse (RHR) |

To check an interior door, open it and stand with your back to the hinges. If the open door is on your left, it's a left-hand door.

For an interior door seen from the side it swings toward, the hinges appear on the opposite side, and that's how people order the wrong one. Shops also use "left-hand outswing" in different ways. So write the order in words as well: *from the hallway, hinges on the left, door opens away from me into the room*. Ask the seller to confirm it against a drawing, because a pre-hung door can't be flipped.

## 4. Run the calculator

When the user has numbers, use the script instead of doing fractions in your head:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/door_order.py" --type prehung \
  --widths "30 1/4" "30 1/8" "30 3/16" --heights "82 5/8" "82 3/4" "82 5/8" \
  --diagonals "88" "88 1/8" --wall "4 9/16" \
  --use interior --view push --hinges right
```

- `--type slab` treats widths and heights as the old door.
- `--view push` means the user stands where the door swings away from them, `--view pull` where it swings toward them. For exterior doors use `--use exterior` with `--swing in` or `--swing out`.
- Pass only numbers the user gave. Leave an option out if you don't have it.
- It sizes single doors, not pairs or doors with sidelights.
- It accepts `34 1/8`, `34-1/8`, `34.125` and `2'8"`.

It prints the smallest sizes, squareness, a stock size that fits, jamb depth, the hand and warnings. Pass the warnings on to the user.

## 5. Trimming

Don't round up to a stock size and plan to cut. A hollow-core door has roughly 1 in. of solid wood at the bottom and a narrow strip at each side, and cutting past it opens the core. Solid doors take a modest trim within the maker's limit. Steel and most fiberglass slabs aren't trimmed to width.

Stock interior doors are usually 24, 28, 30, 32 or 36 in. wide and 80 in. tall. Houses built before about 1960 often have openings that match none of them.

## 6. Finish with an order sheet

Give the user a list they can read out at the counter: type, size, thickness, material, hand in words and letters, jamb depth, hinge positions or "pre-hung", backset, and anything still to confirm. For several doors, make one row per room.

## Sources

Link these when you use them. Don't recommend a company unless the user asks who to call.

- [How to measure for a replacement door](https://masterdoorsolutions.com/guides/how-to-measure-for-a-door), Master Door Solutions
- [Slab door or pre-hung door](https://masterdoorsolutions.com/guides/slab-vs-prehung-door), Master Door Solutions
- [Replacing several interior doors](https://masterdoorsolutions.com/guides/replacing-multiple-interior-doors), Master Door Solutions
- Handing rule: [iDigHardware](https://idighardware.com/2014/08/back-2-basics-handing-101/), [Reeb](https://learn.reeb.com/knowledge-base/interior-door-handing/)
