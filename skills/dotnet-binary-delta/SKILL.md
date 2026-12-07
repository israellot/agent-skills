---
name: dotnet-binary-delta
description: Choose, generate and safely apply binary delta patches in C# and .NET. Use for incremental file updates, asset launchers, VCDIFF interoperability with xdelta3, bounded stream decoding or XDeltaSharp migration.
---

# Build a .NET binary update

Identify the required wire format, installed base, target runtime and peak memory budget. Use a matching codec for an existing format. Compare a compressed full download when no reliable base exists or artifacts are repacked. For human review use a text diff.

For default-table VCDIFF with uncompressed sections on .NET 8–11, consider XDeltaSharp. Install `dotnet add package xdelta`. The namespace is XDeltaSharp. Version 3 takes options objects.

```csharp
using XDeltaSharp;

var source = "release 1"u8;
var target = "release 2"u8;
byte[] patch = Vcdiff.Encode(source, target, new VcdiffEncodeOptions { Optimize = true });
byte[] result = Vcdiff.Decode(source, patch, new VcdiffDecodeOptions { MaxOutputBytes = 1024 });
if (!target.SequenceEqual(result)) throw new InvalidDataException();
```

Check compatibility before choosing dependencies.

- Use `xdelta3 -e -S none -s base.bin new.bin patch.vcdiff` to produce core-compatible patches. For LZMA secondary compression install xdelta.Lzma and use LzmaVcdiff.Decode with expansion and dictionary limits.
- For BLAKE3 armor, xdelta.Blake3 supplies Blake3Armor.Verify (optional) and Require. Embedded hashes alone cannot authenticate a release.
- Encoding takes both inputs in memory. For larger-than-memory encoding consider a file-oriented CLI. Unity, trimming and Native AOT are untested. Verify the target build or run a separate compatible launcher.

For downloaded patches, verify the base and expected target against an authenticated manifest. Call Vcdiff.Decode(source, patch, staged, options) with readable seekable source, sequential patch and fresh readable seekable output streams. Set MaxEncodedWindowBytes, MaxWindowBytes and MaxOutputBytes to application limits. Close streams, check the target digest and only then promote the file. Discard failed output and preserve the original.

Test cross-decoding with real fixtures and compare target bytes. Cover wrong bases, truncation, output limits and failed installs. Measure download bytes, peak memory and apply time. See the [package guide](https://github.com/israellot/xDeltaSharp) for current overloads and add-ons.
