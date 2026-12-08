# Escaping Class Explosion: Alerts via Composition

## Problem Description

Show an inheritance-based alert design that grows too many classes, then
refactor it to composition where channel and priority are separate objects.

## Industry Scenario

An alerting system started with a few classes, but each new channel or
priority created more combinations such as urgent email, urgent SMS, and
urgent Slack alerts.

## Inheritance Version

The inheritance version has separate classes for each combination:

- `EmailAlert`, `SmsAlert`, `SlackAlert`
- `UrgentEmailAlert`, `UrgentSmsAlert`, `UrgentSlackAlert`

This works for a small case, but every new channel or priority multiplies the
number of classes.

## Composition Version

The refactored design uses:

- Channel objects: `EmailChannel`, `SmsChannel`, `SlackChannel`
- Priority objects: `Normal`, `Urgent`
- One `Alert` class that combines them

```python
Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full")
Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report")
```

## Sample Output

```text
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report
```

## Trade-off

Inheritance can model a small, fixed family of types. Composition is better
here because channel and priority vary independently. It avoids class
explosion and makes new combinations possible without creating new subclasses.

## How to Run

```bash
cd t08-Inheritance/t08-p04-alerts-composition-refactor
uv run alert-demo
```

## Learning Outcome

Learned to prefer composition over inheritance when independent behaviors would
otherwise create many subclasses.
