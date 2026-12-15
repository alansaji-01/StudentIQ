
import uuid
import certifi

from datetime import datetime, timezone, timedelta

from functools import lru_cache

from pymongo import MongoClient, DESCENDING

from .config import (
    DATABASE_NAME,
    PREDICTIONS_COLLECTION,
    HISTORY_LIMIT,
    HISTORY_RETENTION_DAYS,
    get_mongodb_uri
)


@lru_cache(maxsize=1)
def get_client():

    uri = get_mongodb_uri()

    if not uri:

        raise RuntimeError(
            "Database credentials are unavailable."
        )

    return MongoClient(

        uri,

        tls=True,

        tlsCAFile=certifi.where(),

        serverSelectionTimeoutMS=5000,

        connectTimeoutMS=5000,

        socketTimeoutMS=10000
    )


def get_collection():

    return get_client()[
        DATABASE_NAME
    ][PREDICTIONS_COLLECTION]


def check_connection():

    try:

        get_client().admin.command("ping")

        return True

    except Exception:

        return False


def initialize_indexes():

    collection = get_collection()

    collection.create_index(

        [
            ("source", 1),
            ("session_id", 1),
            ("created_at", -1)
        ],

        name="studentiq_session_history"
    )

    collection.create_index(

        "prediction_id",

        unique=True,

        partialFilterExpression={
            "prediction_id": {"$type": "string"}
        },

        name="studentiq_prediction_id"
    )

    collection.create_index(

        "expires_at",

        expireAfterSeconds=0,

        name="studentiq_history_expiry"
    )


def validate_session_id(session_id):

    return str(uuid.UUID(str(session_id)))


def save_prediction(result, session_id):

    session_id = validate_session_id(session_id)

    now = datetime.now(timezone.utc)

    prediction_id = str(uuid.uuid4())

    record = {

        "prediction_id": prediction_id,

        "session_id": session_id,

        "source": "streamlit",

        "mode": result["mode"],

        "predicted_grade": float(
            result["predicted_grade"]
        ),

        "predicted_percentage": float(
            result["predicted_percentage"]
        ),

        "academic_status":
            result["academic_status"],

        "at_risk": bool(result["at_risk"]),

        "model": result["model"],

        "model_version": result["model_version"],

        "created_at": now,

        "expires_at": now + timedelta(
            days=HISTORY_RETENTION_DAYS
        )
    }

    get_collection().insert_one(record)

    return prediction_id


def get_prediction_history(session_id):

    session_id = validate_session_id(session_id)

    query = {

        "source": "streamlit",

        "session_id": session_id,

        "expires_at": {
            "$gt": datetime.now(timezone.utc)
        }
    }

    projection = {

        "_id": 0,

        "session_id": 0,

        "expires_at": 0
    }

    return list(

        get_collection()

        .find(query, projection)

        .sort("created_at", DESCENDING)

        .limit(HISTORY_LIMIT)
    )


def delete_prediction_history(session_id):

    session_id = validate_session_id(session_id)

    result = get_collection().delete_many({

        "source": "streamlit",

        "session_id": session_id
    })

    return result.deleted_count
