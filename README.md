[![Build](https://github.com/Faces-of-the-past/facesIO/actions/workflows/python-package.yml/badge.svg)](https://github.com/Faces-of-the-past/facesIO/actions/workflows/python-package.yml)
[![Coverage](https://codecov.io/gh/Faces-of-the-past/facesIO/graph/badge.svg)](https://codecov.io/gh/Faces-of-the-past/facesIO)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Lifecycle: experimental](https://img.shields.io/badge/lifecycle-experimental-orange.svg)](https://lifecycle.r-lib.org/articles/stages.html#experimental)

## Motivation

This repository solves two problems we have now, namely:

1. The need for filtering and managing data from a collection.
2. The need to publish a subset of that data.

In addition, it solves two problems we'll have in the near future:

1. The need of adding data sources from different musea.
2. The need to incorporate review forms from students.

## Vision

In order to make the user's life as easy as possible, we are letting the tool mimick the external complexity. The diagram below shows our vision:

![](docs/diagram-simple.png)

Each object, `Collection`, `Artwork` and `Face` represents an intuitive concept for an art historian. They encapsulate the methods the researchers can use on each of them.

From a data acquisition point of view, we are using an adapter design pattern to simplify the data ingestion from different sources. Check the [developers' readme](README.dev.md) for further information.

## Usage

### Adding manual reviews

Reviewers (e.g. students) check the sitters of each artwork by hand. Their reviews are stored in a jsonl file, one review per line:

```json
{"museum": "RKD", "priref": "5", "status": "edited", "tags": ["anonymous_sitter"], "corrections": {"sitter_ids": ["..."]}, "comment": "", "reviewer": "...", "time": "..."}
```

Add each review to its artwork:

```python
from facesIO.classes import Collection

collection = Collection.from_source("data/rkd_example.xml", museum="RKD")
collection.append_reviews("summary.jsonl")
```

This reads the file once and loops over all artworks. A single artwork can also be reviewed with `artwork.append_review(load_reviews("summary.jsonl"))`, using `facesIO.parsers.load_reviews`.

For each reviewed artwork:

- The corrected sitters **replace** the original `sitter_ids`. Reviewers write the full verified list, and an empty list means "no sitters".
- The review's `status`, `tags`, `comment` and `time` are kept in the artwork's `review` field, so they are exported with `Collection.as_jsonl`. The reviewer's name is left out on purpose.

Artworks without a review keep `review = None`. A file that reviews the same artwork twice raises an error.
