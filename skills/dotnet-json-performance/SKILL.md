---
name: dotnet-json-performance
description: Measure and reduce JSON deserialization time or managed allocations in C# and .NET. Use for selective field extraction, UTF-8 hot paths, large arrays or Native AOT reader selection, including System.Text.Json and JsonSlim.
---

# Optimize a .NET JSON read

Identify the input representation, deployment runtime and values that must survive the read. Preserve the caller's library constraints. Profile conversion, parsing and result construction separately.

## Choose a reader

- Start with System.Text.Json and a narrow model. Use its generated context when reflection is unsuitable. Keep it for custom converters, async enumeration, polymorphic contracts and writing.
- For arbitrary edits use JsonNode. For token-level control evaluate Utf8JsonReader. Early exit changes validation and duplicate handling.
- On .NET 10 with a known synchronous projection, compare JsonSlim against that same narrow baseline. Install `dotnet add package JsonSlim` in the calling project if selected.

## Implement the projection

For JsonSlim 0.1.0, import the consuming project's root namespace (Orders below). The generator discovers concrete calls. A generic wrapper alone needs explicit closed root registration via the JsonSlim assembly attribute JsonSlimSerializable.

```csharp
using Orders;
using System.Text.Json.Serialization;

var bytes = """{"id":42,"details":[1,2]}"""u8;
var key = JsonSlimParser.Deserialize<Key>(bytes);
if (key.Id != 42) throw new InvalidDataException();

public readonly record struct Key([property: JsonPropertyName("id"), JsonRequired] int Id);
```

Use EnumerateArray<T>(stream) on the generated parser for one top-level array. Iterate once to completion to validate trailing input. The caller closes the stream. Map names explicitly and test missing, null, duplicate, escaped and malformed ignored values.

## Verify the gain

Match input bytes, result ownership and validation across readers. Measure warmed release builds and allocated bytes per operation on representative payloads. A numeric struct over existing UTF-8 can avoid managed allocations. Count selected strings, transcoding, boxing and collection materialization in the end-to-end path. For AOT, execute the published binary.

Consult the [API contract](https://github.com/israellot/JsonSlim/blob/main/src/JsonSlim/README.md) and [benchmark methodology](https://github.com/israellot/JsonSlim/tree/main/benchmarks/PublicFixtures) for version-specific details.
