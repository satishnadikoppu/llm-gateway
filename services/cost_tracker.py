usage_log = []


def record_usage(model: str, usage):

    entry = {
        "model": model,
        "prompt_tokens": usage.prompt_tokens,
        "completion_tokens": usage.completion_tokens,
        "total_tokens": usage.total_tokens
    }

    usage_log.append(entry)


def get_usage_stats():

    total_requests = len(usage_log)

    total_tokens = sum(
        entry["total_tokens"] for entry in usage_log
    )

    return {
        "requests": total_requests,
        "tokens": total_tokens
    }
