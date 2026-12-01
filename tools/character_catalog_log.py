"""Read the most recent complete catalog checkpoint without loading its history."""
import json


def read_last_checkpoint(path):
    with path.open('rb') as stream:
        stream.seek(0, 2)
        end = stream.tell()
        if not end:
            raise ValueError('Checkpoint log is empty')
        stream.seek(end - 1)
        if stream.read(1) != b'\n':
            raise ValueError('Checkpoint log has an incomplete final line')
        position = end - 1
        chunks = []
        while position:
            size = min(65536, position)
            position -= size
            stream.seek(position)
            block = stream.read(size)
            separator = block.rfind(b'\n')
            if separator >= 0:
                chunks.append(block[separator + 1:])
                break
            chunks.append(block)
        raw = b''.join(reversed(chunks))
        if not raw.strip():
            raise ValueError('Checkpoint log has an empty final record')
        return json.loads(raw.decode('utf-8'))


def read_recent_checkpoints(path, limit=2):
    """Return newest complete records first, reading only as far back as needed."""
    if limit < 1:
        raise ValueError('Checkpoint limit must be positive')
    with path.open('rb') as stream:
        stream.seek(0, 2)
        end = stream.tell()
        if not end:
            raise ValueError('Checkpoint log is empty')
        stream.seek(end - 1)
        if stream.read(1) != b'\n':
            raise ValueError('Checkpoint log has an incomplete final line')
        position, pending, records = end - 1, b'', []
        while position and len(records) < limit:
            size = min(65536, position)
            position -= size
            stream.seek(position)
            parts = (stream.read(size) + pending).split(b'\n')
            pending = parts[0]
            for raw in reversed(parts[1:]):
                if not raw.strip():
                    raise ValueError('Checkpoint log has an empty record')
                records.append(json.loads(raw.decode('utf-8')))
                if len(records) == limit:
                    break
        if position == 0 and len(records) < limit:
            if not pending.strip():
                raise ValueError('Checkpoint log has an empty record')
            records.append(json.loads(pending.decode('utf-8')))
        return records
