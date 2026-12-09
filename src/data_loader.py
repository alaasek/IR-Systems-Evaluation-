"""Load MEDLINE documents, queries, and relevance judgments."""
from pathlib import Path
import re
from typing import Dict, Set, Tuple

from .config import DOCUMENTS_FILE, QUERIES_FILE, QRELS_FILE


def load_medline_records(file_path: Path) -> Dict[int, str]:
    """
    Read MED.ALL or MED.QRY.

    MEDLINE records use:
        .I <identifier>
        .W
        <one or more lines of text>

    Text is collected until the next .I record.
    """
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}\n"
            "Check that MED.ALL / MED.QRY is inside the project's data/ folder."
        )

    records: Dict[int, str] = {}
    current_id = None
    collecting_text = False
    text_lines = []

    def save_current():
        if current_id is not None:
            text = " ".join(line.strip() for line in text_lines).strip()
            if not text:
                raise ValueError(
                    f"Record {current_id} in {file_path.name} has no .W text."
                )
            if current_id in records:
                raise ValueError(
                    f"Duplicate record ID {current_id} in {file_path.name}."
                )
            records[current_id] = text

    with file_path.open("r", encoding="utf-8", errors="replace") as f:
        for line_number, raw_line in enumerate(f, start=1):
            line = raw_line.rstrip("\r\n")

            id_match = re.match(r"^\.I\s+(\d+)\s*$", line)
            if id_match:
                save_current()
                current_id = int(id_match.group(1))
                text_lines = []
                collecting_text = False
                continue

            if line.strip() == ".W":
                if current_id is None:
                    raise ValueError(
                        f".W found before any .I record at line {line_number} "
                        f"in {file_path.name}."
                    )
                collecting_text = True
                continue

            # Ignore structural fields before .W; collect all lines after .W.
            if collecting_text:
                text_lines.append(line)

    save_current()

    if not records:
        raise ValueError(f"No MEDLINE records were found in {file_path}.")
    return records


def load_qrels(file_path: Path = QRELS_FILE) -> Dict[int, Dict[int, int]]:
    """
    Read MED.REL rows:
        query_id iteration document_id relevance

    Return:
        {query_id: {document_id: relevance_grade}}
    """
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Relevance file not found: {file_path}")

    qrels: Dict[int, Dict[int, int]] = {}

    with file_path.open("r", encoding="utf-8", errors="replace") as f:
        for line_number, line in enumerate(f, start=1):
            if not line.strip():
                continue

            parts = line.split()
            if len(parts) != 4:
                raise ValueError(
                    f"Malformed qrels row at {file_path.name}:{line_number}. "
                    f"Expected 4 columns, got {len(parts)}: {line!r}"
                )

            try:
                query_id, _iteration, document_id, relevance = map(int, parts)
            except ValueError as exc:
                raise ValueError(
                    f"Non-integer value in {file_path.name}:{line_number}: {line!r}"
                ) from exc

            qrels.setdefault(query_id, {})
            if document_id in qrels[query_id]:
                raise ValueError(
                    f"Duplicate judgment for query {query_id}, "
                    f"document {document_id}."
                )
            qrels[query_id][document_id] = relevance

    if not qrels:
        raise ValueError(f"No relevance judgments found in {file_path}.")
    return qrels


def load_dataset(
    documents_file: Path = DOCUMENTS_FILE,
    queries_file: Path = QUERIES_FILE,
    qrels_file: Path = QRELS_FILE,
) -> Tuple[Dict[int, str], Dict[int, str], Dict[int, Dict[int, int]]]:
    """Load the three MEDLINE files and validate cross-references."""
    documents = load_medline_records(documents_file)
    queries = load_medline_records(queries_file)
    qrels = load_qrels(qrels_file)

    unknown_queries = set(qrels) - set(queries)
    unknown_documents = {
        doc_id
        for judgments in qrels.values()
        for doc_id in judgments
        if doc_id not in documents
    }

    if unknown_queries:
        raise ValueError(f"Qrels contain unknown query IDs: {sorted(unknown_queries)}")
    if unknown_documents:
        raise ValueError(
            f"Qrels contain unknown document IDs: {sorted(unknown_documents)}"
        )

    return documents, queries, qrels
