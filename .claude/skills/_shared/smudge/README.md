# Checking for smudges and stray opacity

Use this [editing procedure](../../../../Docs/rules/video-editing.md#smudges-and-stray-opacity) on every new edit, reused composite, recrop and revision. Keep evidence private. This inspection adds no owner approval round. It never certifies a movie for release.

## Before compositing

List each product cutout, foreground, key, overlay and reused composite by source and placement. Decide what may appear from the intended design or a clean independent reference. Leave room for intended shadows, translucent glass, hair, motion blur, feathering and reflections. Deriving the allowed area from the suspect alpha would excuse every error.

From the project root with the editing Python environment, run one of these on each native RGBA layer. Save the output and check the exit code.

```sh
tool=.claude/skills/_shared/smudge/check.py
python3 -B "$tool" --first-allowed-row "$FIRST_ROW" "$LAYER" > "$REPORT"
python3 -B "$tool" --allowed-mask "$MASK" "$LAYER" > "$REPORT"
```

- Choose a zero-based first allowed row only when all rows above must be clear. Otherwise use an independent, same-size grayscale mask with black where nothing belongs and white where the layer may be visible. An 8-bit mask can describe a 16-bit layer. No resizing or opacity cutoff.
- For animations inspect every frame in a lossless RGBA sequence, grouped only when the intended area matches. Pass multiple paths in order, split long sequences into bounded batches, and compare report count with expected frame count. Use `--allow-empty` only on intentional transparent frames. Never flatten a layer to run this check.
- Exit 0 means the declared clear area contains no nonzero opacity and foreground is present unless excused. Exit 1 means investigate. Exit 2 means incomplete. A missing layer, missing frames, bad mask or unavailable dependency is never a pass. JSON lines identify the inputs, offending pixel count, peak alpha and up to 20 island boxes in x, y, width, height, pixel count order.
- Inspect the actual composite at 1:1 against black, white and a contrasting solid. Lift the shadows in the viewer for a second look. Confirm the actual intended pixels before changing anything. If faulty, repair only the offending layer in a new file, protect the original and repeat the test on the exact layer consumed by the renderer.

## On the actual export

For every framing, crop and transition, compare moving picture at normal contrast and at lifted shadow levels against aligned clean source. Follow hands across dark fabric and other moving textures. Check newly exposed areas after dissolves and reframing. Locate specks fixed in screen space while the subject moves. Exclude planned text, graphics and stationary objects. Test a suspicious spot on the camera original, background, composite and final encoded file at the same instant. If only flattened footage exists, record the lack of alpha, then do the full motion and source comparison. Never grant a matte pass to flattened media.

For a confirmed defect, map its complete affected footprint through every transform, reuse and blend. Inspect that area across every affected frame against the aligned clean reference, including hands crossing it. After the fix, verify no patch freezes texture and no legit detail disappears. Check the unchanged timing, sound and captions. Record the exact export hash, named layers, reports, tested ranges, native close-ups, repairs and outcomes. Include representative normal and lifted views in the existing independent review. No still sheet alone can clear a moving shot.

## Repeatable tests

Run `python3 -B .claude/skills/_shared/smudge/test_check.py`. The tests include a single alpha value of 1, attached and detached remnants, a faulty middle frame, valid feathering and bad inputs. For the December 2026 All American Greens VSL reference, only that product layer used row 1400. The rejected original had 4,837 stray pixels in six islands. The corrected mask had zero, with original product opacity unchanged. Never transfer the row number to another design.
