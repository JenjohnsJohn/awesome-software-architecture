# Awesome Software Architecture

Select a C4 diagram for a specific reader question.

## Decision

Start with context to discuss external users and systems. Zoom into containers to show running applications and data stores. Use a component view to explain responsibilities inside one container.

## Reading path

1. [Map the system boundary](https://c4model.com/diagrams/system-context)
2. [Show applications and stores](https://c4model.com/diagrams/container)
3. [Describe internal responsibilities](https://c4model.com/diagrams/component)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def diagram(question):
    return {"users": "context", "applications": "container",
            "internal roles": "component"}.get(question, "clarify scope")

assert diagram("users") == "context"
assert diagram("applications") == "container"
assert diagram("timing") == "clarify scope"
```

## Limitations

A small reading aid for three question types. Additional C4 views may suit runtime or deployment questions. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
