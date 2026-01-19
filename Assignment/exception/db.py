#   this is my program

from sqlalchemy import text
from sqlalchemy.exc import IntegrityError, DataError, OperationalError
from fastapi import HTTPException

try:
    if not isinstance(input_data, dict):
        raise_error(500, 'Upstream node did not return a dict')

    claim_info_id = input_data.get('CLAIM_INFO_ID')
    if not claim_info_id:
        raise_error(400, 'CLAIM_INFO_ID is required')

    row = db.execute(
        text('SELECT * FROM `CLAIM_INFO` WHERE `CLAIM_INFO_ID` = :id'),
        {'id': claim_info_id}
    ).mappings().first()

    if not row:
        raise_error(400, f'CLAIM_INFO not found for id: {claim_info_id}')

    # Attach existing record for downstream use
    existing = dict(row)
    result = {**input_data, 'existing': existing}
    return result

except HTTPException:
    raise

except IntegrityError as exc:
    raise_error(409, 'Record already exists or constraint violated', exc)

except DataError as exc:
    raise_error(400, 'Invalid data format', exc)

except OperationalError as exc:
    raise_error(503, 'Database temporarily unavailable', exc)

except (TypeError, ValueError, KeyError) as exc:
    raise_error(400, 'Invalid input', exc)

except Exception as exc:
    raise_error(500, 'Unexpected error during existence check', exc)