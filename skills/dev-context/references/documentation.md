# Document Format

- main format: Markdown
  - For specification, refer to:
    - [CommonMark Spec](https://spec.commonmark.org)      
    - [GitHub Flavored Markdown Spec](https://github.github.com/gfm/)
  - For syntax and introduction, refer to:
    - [Markdown Basic Syntax](https://www.markdownguide.org/basic-syntax/)
    - [Markdown Link to a Section or Header: Anchor Syntax and Examples](https://www.markdowntools.com/blog/markdown-link-to-section#dashes-and-spaces-in-header-links)
  - For example showcasing the syntax, refer to [Markdown Viewer Default Template](../assets/markdown-examples.md)
- extra features
  - text-based diagramming tools
    - e.g. mermaid diagram
  - math equations
  - avoid too much usage of HTML features

# Document Writing

- apply the core ideas of ASD-STE100 writing guidance to the documnet writing.

# Document Structuring

- for each document, always keep a oneline-style TOC at the beginning,
  - in case of a `README.md` of a directory, use this TOC to track the structure of this directory
  - in case of an individual document, use this TOC to track the structure of this document (sections/chapters/etc.)
- once modify/add/delete a document, update relevant references/indexes.
  - including the directory-level `README.md`, the document-level TOC, etc.

# Design Documents (Design-Doc)

- while writing the code of a complex system, always maintain a high-level design document (design-doc) that
  - concisely presents the layout of the system
  - describes key behaviorial characteristics such as
    - the state transition/control flow/flow chart,
    - the workflow,
    - the UML (e.g. the UML sequence diagram),
    - etc.
  - present an inventory of the system-level interface
    - API, description, etc.
- timely update the design-doc after making changes to the code.
