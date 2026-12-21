def diagram(question):
    return {"users": "context", "applications": "container",
            "internal roles": "component"}.get(question, "clarify scope")


if __name__ == "__main__":
    assert diagram("users") == "context"
    assert diagram("applications") == "container"
    assert diagram("timing") == "clarify scope"
    print("All examples passed")
