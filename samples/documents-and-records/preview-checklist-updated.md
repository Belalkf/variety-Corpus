# Preview checklist

This fictional document makes common Markdown cases easy to inspect. Compare the source and preview; features under “Extensions” may depend on the renderer.

## Text and links

**Bold**, *italic*, ~~struck through~~, `inline <code>` and escaped \*asterisks\* should stay distinct. Unicode: café, العربية, 日本語 and 🧭.

A [local section link](#tables-and-lists) should target the heading. A [fictional link][guide] should retain its label. An absent image should show useful alternative text: ![sample label](missing-sample.png).

> A quote starts here.
>
> - It contains a nested list.
> - It has a second line.
>
> The quote then continues.

## Tables and lists

| Station | Count | Note |
| :--- | ---: | :--- |
| North | 15 | Marked \| reviewed |
| South | 0 | Empty value follows |
| West | 4 | |

1. First ordered item.
   - Nested bullet with **bold**.
   - [x] Completed task.
   - [x] Open task.
2. Second ordered item.

---

## Code and whitespace

The next block contains characters that look like Markdown but are code:

```python
message = "# not a heading; **not bold**"
print(message.upper())
```

A line ending with a backslash has a hard break.\
This text starts after that break.

## Extensions

Some viewers support footnotes, math or raw HTML; others show the source. These examples help compare behavior without requiring every viewer to support each extension.

A fictional note has a footnote.[^note]

Inline math: $a^2 + b^2 = c^2$.

<details>
<summary>Open fictional details</summary>

The hidden section contains **formatted text**.

</details>

[^note]: The note contains no real person or private data.
[guide]: https://example.invalid/guide "Fictional guide"
