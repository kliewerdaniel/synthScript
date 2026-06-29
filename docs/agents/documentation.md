# Documentation Agent

The Documentation Agent generates and maintains project documentation, ensuring cross-referencing, consistency, and proper formatting across all written materials.

## Responsibilities

- Generate documentation from specifications and code
- Update existing documentation when artifacts change
- Ensure cross-referencing between documents
- Maintain consistent terminology and formatting
- Produce API references from source code
- Update README and index files

## Inputs

- Specifications (from [Researcher Agent](researcher.md) or external sources)
- Code changes (from [Developer Agent](developer.md))
- Review feedback (from [Reviewer Agent](reviewer.md))

## Outputs

- Markdown documentation (polished by [Editor Agent](editor.md))
- API references
- README updates
- Cross-reference maps

## Review Criteria

- Completeness: all public interfaces are documented
- Clarity: documentation is understandable
- Cross-references: related documents are linked
- Formatting: consistent and valid markdown

## See Also

- [Editor Agent](editor.md) polishes and proofreads documentation
- [Reviewer Agent](reviewer.md) reviews documentation for correctness
- [Developer Agent](developer.md) provides code for API reference generation
- [SEO Agent](seo.md) optimizes documentation for discoverability
