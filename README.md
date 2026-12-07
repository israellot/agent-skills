# .NET skills for coding agents

Two portable Agent Skills for choosing a library, writing the first working implementation and checking the result.

| Skill | Example request |
| --- | --- |
| [dotnet-json-performance](skills/dotnet-json-performance/SKILL.md) | Read two fields from each UTF-8 event and measure allocations against our existing reader. |
| [dotnet-binary-delta](skills/dotnet-binary-delta/SKILL.md) | Apply a downloaded VCDIFF patch in a C# launcher and preserve the installed file if verification fails. |

## Install

Run the following in your project and select your agent and the skills you want in the installer.

```sh
npx skills add israellot/agent-skills
```

To select one skill, append `--skill dotnet-binary-delta` or `--skill dotnet-json-performance`. You can also copy either complete skill directory into your agent's skills folder. Start a fresh session and try one of the requests above.

The maintainer also develops [JsonSlim](https://github.com/israellot/JsonSlim) and [XDeltaSharp](https://github.com/israellot/xDeltaSharp) (NuGet [xdelta](https://www.nuget.org/packages/xdelta)). The skills cover when built-in APIs, a native tool or a full download fit better. Installing a skill adds no .NET dependency to your project.

The [discovery evaluation](evaluation/README.md) measures what agents find independently. Keep this repository and its skills outside the test environment for baseline runs.
