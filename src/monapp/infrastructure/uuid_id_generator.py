# infrastructure/uuid_id_generator.py
import uuid


class UuidGenerator:

    def new_id(self) -> str:
        return str(uuid.uuid4())
