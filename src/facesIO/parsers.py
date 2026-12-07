import json
from lxml import etree as ET
from collections.abc import Iterator

def iter_rkd_records(source: str) -> Iterator[ET._Element]:
    """Yield the <record> elements of an RKD export one by one, freeing each after use.

    Reading record by record keeps memory flat, so huge exports don't crash.

    Parameters
    ----------
    source : str or Path
        Path to the RKD XML export.

    Yields
    ------
    lxml.etree._Element
        One <record> element. It is cleared as soon as the next one is
        requested, so extract what you need (e.g. with `ArtworkRKD`) before that.
    """
    # Return the records one by one
    for _, record in ET.iterparse(source, tag="record"):
        yield record

        # Throw away the garbage
        record.clear() # Empty the current record contents
        while record.getprevious() is not None: # Detach already-processed records from the parent
            del record.getparent()[0]


def load_reviews(file: str) -> dict[str, dict]:
    """Read a jsonl file of manual reviews, indexed by the uid of the reviewed artwork.

    Each line is one review, with at least ``museum``, ``priref``, ``status``,
    ``tags`` and ``corrections``. Read the file once, then pass the result to
    `Artwork.append_review` for each artwork.

    Parameters
    ----------
    file : str or Path
        Path to the jsonl file of reviews (e.g. ``summary.jsonl``).

    Returns
    -------
    dict[str, dict]
        Reviews keyed like `Artwork.uid`, i.e. ``"<museum>-<priref>"`` (e.g. ``"RKD-5"``).

    Raises
    ------
    ValueError
        If the same artwork is reviewed twice, since it's not clear which review should win.
    """
    reviews = {}
    with open(file, 'r', encoding='utf-8') as f:
        for line in f:
            if not line.strip(): # Skip empty lines, e.g. a trailing one
                continue
            review = json.loads(line)
            uid = f"{review['museum']}-{review['priref']}" # Same format as Artwork.uid
            if uid in reviews:
                raise ValueError(f"Artwork {uid} is reviewed more than once in {file}")
            reviews[uid] = review
    return reviews
