"""Bulk customer import that reports every bad record at once."""


def validate(record: dict) -> int:
    """Validate one customer record and return its id."""
    customer_id = record["id"]

    try:
        age = record["age"]
    except KeyError:
        # Replace the raw "age" key error with a useful record-level message.
        raise KeyError(f"id {customer_id}: missing age") from None

    if not isinstance(age, int):
        # The import contract reports every bad value as ValueError, so a
        # non-integer age uses the same group as a negative age.
        raise ValueError(f"id {customer_id}: age must be int")  # noqa: TRY004
    if age < 0:
        raise ValueError(f"id {customer_id}: age must be >= 0")

    return customer_id


def import_customers(records: list[dict]) -> list[int]:
    """Import all valid records, then raise one ExceptionGroup if any failed.

    Collecting errors means the caller sees every problem in a single report
    instead of stopping at the first bad record.
    """
    imported: list[int] = []
    errors: list[Exception] = []

    for record in records:
        try:
            imported.append(validate(record))
        except (ValueError, KeyError) as error:
            # Keep going: one bad record must not stop the batch.
            errors.append(error)

    # Print the success list before raising so the report shows both sides.
    print("imported ids:", imported)

    if errors:
        # One group carries all failures to the caller.
        raise ExceptionGroup("import failed", errors)

    return imported
