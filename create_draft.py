import uuid
import pyJianYingDraft as draft
import time
from draft_cache import DRAFT_CACHE, update_cache

def create_draft(width=1080, height=1920):
    """
    Create new CapCut draft
    :param width: Video width, default 1080
    :param height: Video height, default 1920
    :return: (script, draft_id)
    """
    # Generate timestamp and draft_id
    now = int(time.time())
    unique_id = uuid.uuid4().hex[:8]
    draft_id = f"dfd_cat_{now}_{unique_id}"

    # Create CapCut draft with specified resolution
    script = draft.Script_file(width, height)

    # Replace template's create_time: 0 and update_time: 0 with current timestamp
    script.content["create_time"] = now
    script.content["update_time"] = now

    # Store in global cache
    update_cache(draft_id, script)

    return script, draft_id


def get_or_create_draft(draft_id=None, width=1080, height=1920):
    """
    Get or create CapCut draft
    :param draft_id: Draft ID, if None or not in cache, create new draft
    :param width: Video width, default 1080
    :param height: Video height, default 1920
    :return: (draft_id, script)
    """
    global DRAFT_CACHE

    if draft_id is not None and draft_id in DRAFT_CACHE:
        print(f"Getting draft from cache: {draft_id}")
        update_cache(draft_id, DRAFT_CACHE[draft_id])
        return draft_id, DRAFT_CACHE[draft_id]

    print("Creating new draft")
    script, generate_draft_id = create_draft(width=width, height=height)
    return generate_draft_id, script
