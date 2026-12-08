# python-core-oo-Dheeraj_Buchha

# Topic 11 — Exception Handling

Focus: handling errors deliberately, with clean-up guarantees, custom exception
types, exception chaining and grouped errors.

## Problems

| # | Problem | Exception Focus | Difficulty |
| - | ------- | --------------- | ---------- |
| 11.1 | [ATM Withdrawal Flow](t11-Exception-Handling/t11-p01-atm-withdrawal-flow/) | `try`/`except`/`else` and specific exceptions | Easy |
| 11.2 | [Safe CSV Upload Processing with Clean-up](t11-Exception-Handling/t11-p02-safe-csv-upload-processing/) | Partial failures and guaranteed clean-up | Intermediate |
| 11.3 | [Consistent API Error Responses](t11-Exception-Handling/t11-p03-consistent-api-error-responses/) | Hierarchies, chaining and safe responses | Hard |
| 11.4 | [Bulk Customer Import with ExceptionGroup](t11-Exception-Handling/t11-p04-bulk-customer-import/) | Aggregated failures and `except*` | Hard |
| 11.5 | [Order Fulfillment with Rollback of Completed Steps](t11-Exception-Handling/t11-p05-order-fulfillment-saga/) | Compensating transactions | Hard |

## Exception Techniques

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Catch only expected input errors | `try`/`except`/`else` | `atm_withdraw()` |
| Guarantee clean-up | `try`/`finally` and `with` | CSV file and lock removal |
| Report every bad row | Per-row `try` | `process_csv()` |
| Model domain failures | Custom exception classes | `AppError`, `InvalidAmountError` |
| Preserve the original cause | `raise ... from` | `ServiceUnavailable` from `TimeoutError` |
| Avoid leaking internals | Generic 500 mapping | `to_response()` |
| Aggregate many failures | `ExceptionGroup` | `import_customers()` |
| Handle failures by type | `except*` | `except* ValueError` |
| Undo completed work | Saga compensation | `run_saga()` |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t11-Exception-Handling/t11-p01-atm-withdrawal-flow
uv run atm-demo
```

## Learning Outcomes

- Catch only the exceptions that are expected.
- Guarantee resource clean-up with `with` and `finally`.
- Keep batch jobs running after row-level failures.
- Build consistent, client-safe error contracts.
- Preserve causes with `raise ... from` while hiding internals.
- Report every problem at once with `ExceptionGroup` and `except*`.
- Roll back completed steps with compensating transactions.

---

# Topic 10 — Dataclasses

Focus: concise data-holding classes with defaults, validation, immutability,
serialization and ordering, using the `dataclasses` module.

## Problems

| # | Problem | Dataclass Focus | Difficulty |
| - | ------- | --------------- | ---------- |
| 10.1 | [Retail Product Catalog Records](t10-Dataclasses/t10-p01-retail-product-catalog/) | Frozen immutable records | Easy |
| 10.2 | [Patient Record with Safe Defaults](t10-Dataclasses/t10-p02-patient-record-safe-defaults/) | Mutable defaults and `default_factory` | Easy |
| 10.3 | [Order with Validated Line Items](t10-Dataclasses/t10-p03-order-validated-line-items/) | `__post_init__` validation and properties | Intermediate |
| 10.4 | [Application Configuration Loader](t10-Dataclasses/t10-p04-application-config-loader/) | `fields`, `asdict` and `replace` | Intermediate |
| 10.5 | [Event-Sourced Account with Typed Events](t10-Dataclasses/t10-p05-event-sourced-account/) | Frozen, slots, kw_only and serialization | Hard |

## Dataclass Features

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Prevent accidental edits | `frozen=True` | `Product` records |
| Safely default to a list | `field(default_factory=list)` | Patient allergies |
| Reject invalid objects | `__post_init__` | Positive order quantity |
| Derive a value | Property | `Order.total` |
| Discover accepted keys | `fields()` | Config loading |
| Convert to a dictionary | `asdict()` | JSON serialization |
| Copy with changes | `replace()` | Debug config copy |
| Save memory per record | `slots=True` | Bank events |
| Force named arguments | `kw_only=True` | Bank events |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t10-Dataclasses/t10-p01-retail-product-catalog
uv run catalog-demo
```

## Learning Outcomes

- Replace boilerplate data classes with `@dataclass`.
- Use frozen instances for safe, immutable records.
- Avoid shared mutable defaults with `default_factory`.
- Validate data before invalid objects can exist.
- Serialize, reload and copy configuration safely.
- Model immutable domain events that round-trip through JSON.

---

# Topic 9 — Polymorphism

Focus: one interface, many behaviors, through method overriding, duck typing,
abstract base classes, factories, strategy objects and registry-based dispatch.

## Problems

| # | Problem | Polymorphism Focus | Difficulty |
| - | ------- | ------------------ | ---------- |
| 9.1 | [Flooring Cost Estimator for Mixed Room Shapes](t09-Polymorphism/t09-p01-flooring-cost-estimator/) | Method overriding and a common interface | Easy |
| 9.2 | [Checkout with Card, UPI and Wallet](t09-Polymorphism/t09-p02-checkout-payment-methods/) | Duck typing and the open-closed principle | Intermediate |
| 9.3 | [Report Exporters Using ABC and a Factory](t09-Polymorphism/t09-p03-report-exporters-abc-factory/) | Abstract base classes and factories | Hard |
| 9.4 | [Airline Dynamic Pricing Strategies](t09-Polymorphism/t09-p04-airline-dynamic-pricing/) | Strategy pattern and rule composition | Hard |
| 9.5 | [Multi-Country Tax Calculators](t09-Polymorphism/t09-p05-multi-country-tax-calculators/) | Polymorphism with a registry | Hard |

## Polymorphism Patterns

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Treat different types the same way | Shared method interface | `Shape.area()` |
| Accept any object that fits | Duck typing | `checkout(methods, amount)` |
| Enforce an interface | Abstract base class | `Exporter.export()` |
| Choose an implementation | Factory | `get_exporter("csv")` |
| Swap business rules | Strategy objects | `price(base, context, strategies)` |
| Add behavior without edits | Registry decorator | `@register("IN")` |
| Reuse a domain value | Package dependency | `Money` from topic 7 |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t09-Polymorphism/t09-p01-flooring-cost-estimator
uv run flooring-estimate
```

## Learning Outcomes

- Depend on a shared method instead of concrete classes.
- Use duck typing where a formal interface is unnecessary.
- Enforce contracts with abstract base classes.
- Select implementations through a small factory.
- Compose changing rules with strategy objects.
- Register new behavior without modifying existing code.

---

# Topic 8 — Inheritance

Focus: reusing and specializing behavior with `super()`, multi-level
hierarchies, cooperative mixins, method resolution order, the Template Method
pattern, and knowing when composition is the better choice.

## Problems

| # | Problem | Inheritance Focus | Difficulty |
| - | ------- | ----------------- | ---------- |
| 8.1 | [Vehicle Rental Pricing](t08-Inheritance/t08-p01-vehicle-rental-pricing/) | Basic inheritance and method overriding | Easy |
| 8.2 | [Payroll for Engineers and Managers](t08-Inheritance/t08-p02-payroll-engineers-managers/) | `super()` and extending parent behavior | Intermediate |
| 8.3 | [Audit, Timestamp and Soft-Delete Mixins](t08-Inheritance/t08-p03-hospital-billing-mixins/) | Cooperative mixins and the MRO | Hard |
| 8.4 | [Escaping Class Explosion: Alerts via Composition](t08-Inheritance/t08-p04-alerts-composition-refactor/) | Composition over inheritance | Hard |
| 8.5 | [Insurance Premium Engine with Template Method](t08-Inheritance/t08-p05-insurance-premium-template-method/) | Template Method pattern | Hard |

## Inheritance Patterns

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Share common setup | Base class | `Vehicle` name and daily rate |
| Specialize one step | Method overriding | `Car.rent_cost()` adds insurance |
| Extend parent logic | `super()` | Engineer bonus and manager allowance |
| Compose reusable behavior | Cooperative mixins | Audit, timestamp and soft-delete |
| Understand call order | Method resolution order | `Invoice.__mro__` |
| Avoid class explosion | Composition | `Alert(channel, priority)` |
| Fix a workflow, vary the steps | Template Method | `Policy.premium()` |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t08-Inheritance/t08-p01-vehicle-rental-pricing
uv run vehicle-rental
```

## Learning Outcomes

- Reuse shared state and behavior through a base class.
- Extend parent methods with `super()` instead of duplicating logic.
- Build cooperative mixins that pass control along the MRO.
- Read a class's method resolution order to predict which method runs.
- Refactor inheritance explosions into composable parts.
- Keep a workflow fixed with the Template Method pattern while products vary.

---

# Topic 7 — OO Python: Class and Object

Focus: modeling real-world entities with classes, encapsulation, properties,
class versus instance state, custom exceptions, and special methods.

## Problems

| # | Problem | OO Focus | Difficulty |
| - | ------- | -------- | ---------- |
| 7.1 | [Savings Account Basics](t07-OO-Python-Class-and-Object/t07-p01-savings-account-basics/) | Encapsulated state and validation | Easy |
| 7.2 | [Employee Directory Record](t07-OO-Python-Class-and-Object/t07-p02-employee-directory-record/) | `__str__` versus `__repr__` | Easy |
| 7.3 | [Shopping Cart with Shared Tax Configuration](t07-OO-Python-Class-and-Object/t07-p03-shopping-cart-shared-tax-configuration/) | Class attributes, classmethods and staticmethods | Intermediate |
| 7.4 | [Parking Lot Management](t07-OO-Python-Class-and-Object/t07-p04-parking-lot-management/) | Stateful objects and custom exceptions | Intermediate |
| 7.5 | [Money Value Object for a Billing System](t07-OO-Python-Class-and-Object/t07-p05-money-value-object-billing-system/) | Immutability and operator overloading | Hard |

## Object Design Patterns

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Protect an object's rules | Private state and methods | Savings account balance |
| Format for users and developers | `__str__` and `__repr__` | Employee directory record |
| Share configuration across objects | Class attributes | Shopping cart GST rate |
| Build alternative constructors | `@classmethod` | `Cart.from_items()` |
| Reuse behaviour without object state | `@staticmethod` | `Cart.format_money()` |
| Expose derived values safely | Read-only properties | Cart totals and free slots |
| Signal domain failures | Custom exceptions | Full lot and invalid ticket |
| Model a domain value | Immutability and operator overloading | `Money` arithmetic |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t07-OO-Python-Class-and-Object/t07-p01-savings-account-basics
uv run savings-account
```

## Learning Outcomes

- Keep object state valid by routing changes through methods.
- Choose readable `__str__` output and unambiguous `__repr__` output.
- Distinguish class state from instance state.
- Use classmethods, staticmethods and computed properties appropriately.
- Represent domain failures with dedicated exception types.
- Build immutable value objects that are safe in sets and as dictionary keys.

---

# Topic 6 — Virtual Environments and pip

Focus: isolated, reproducible, auditable Python environments.

## Problems

| # | Problem | Environment Focus | Difficulty |
| - | ------- | ----------------- | ---------- |
| 6.1 | [New Developer Onboarding Environment](t06-Virtual-environments-and-pip/t06-p01-new-developer-onboarding-environment/) | Project isolation and interpreter verification | Easy |
| 6.2 | [Reproducible Build for Deployment](t06-Virtual-environments-and-pip/t06-p02-reproducible-deployment-build/) | Frozen dependency versions | Easy |
| 6.3 | [Separating Runtime and Developer Dependencies](t06-Virtual-environments-and-pip/t06-p03-runtime-and-dev-dependencies/) | Optional development dependencies | Intermediate |
| 6.4 | [Resolving a Dependency Conflict](t06-Virtual-environments-and-pip/t06-p04-resolving-dependency-conflict/) | `pip check` and constraints | Intermediate |
| 6.5 | [Supply-Chain Security Audit and Hash-Locked Install](t06-Virtual-environments-and-pip/t06-p05-supply-chain-security-audit/) | Vulnerability audit and artifact hashes | Hard |

## Environment Management Patterns

| Need | Tool or practice | Example in this topic |
| ---- | ---------------- | --------------------- |
| Isolate one project's packages | `venv` | Developer onboarding |
| Recreate a dependency set | `pip freeze` | Deployment build |
| Keep production installs lean | Optional extras | Runtime and dev dependencies |
| Resolve package incompatibility | `pip check` and constraints | SDK conflict |
| Secure package installs | `pip-audit` and `--require-hashes` | Supply-chain audit |

Each problem is an independent `uv` workspace member. See the individual
README for setup commands and platform-specific instructions.

---

# Topic 5 — Modules

Focus: organizing reusable code into modules and packages, using imports and
main guards, and loading code dynamically from configuration.

## Problems

| # | Problem | Module Focus | Difficulty |
| - | ------- | ------------ | ---------- |
| 5.1 | [Signup Form Validators Module](t05-Modules/t05-p01-signup-form-validators/) | Reusable modules and imports | Easy |
| 5.2 | [Logistics Unit Conversion Module](t05-Modules/t05-p02-logistics-unit-conversion/) | Constants and `__name__` guard | Easy |
| 5.3 | [E-Commerce Toolkit Package Layout](t05-Modules/t05-p03-ecommerce-toolkit/) | Packages and public APIs | Intermediate |
| 5.4 | [Payment Provider Loader from Configuration](t05-Modules/t05-p04-payment-provider-loader/) | Dynamic imports | Intermediate |
| 5.5 | [Fixing a Circular Import in a Banking Package](t05-Modules/t05-p05-banking-circular-import/) | Dependency direction and type-only imports | Hard |

## Module Design Patterns

| Need | Module feature | Example in this topic |
| ---- | -------------- | --------------------- |
| Share behavior between applications | Importable modules | Signup validators |
| Reuse code and run it as a command | Main guard | Logistics unit conversion |
| Organize a growing library | Packages and relative imports | E-commerce toolkit |
| Select integrations from settings | Dynamic imports | Payment providers |
| Resolve cyclic dependencies | Shared types or `TYPE_CHECKING` | Banking package |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t05-Modules/t05-p02-logistics-unit-conversion
uv run python -m logistics.units 5 km
```

## Learning Outcomes

- Reuse functions through well-defined modules and imports.
- Keep imports free of command-line side effects.
- Split libraries into packages with clear public APIs.
- Dynamically load configured integrations.
- Design module dependencies to avoid circular imports.

---

# Topic 4 — Functions

## Focus

Designing clear function APIs with default, keyword-only and variadic
parameters, returning related values, and using first-class functions,
closures and decorators.

## Problems

| # | Problem | Function Focus | Difficulty |
| - | ------- | -------------- | ---------- |
| 4.1 | [Forex Currency Converter](t04-Functions/t04-p01-forex-currency-converter/) | Default and keyword-only arguments | Easy |
| 4.2 | [Patient BMI Screening](t04-Functions/t04-p02-patient-bmi-screening/) | Multiple return values and validation | Easy |
| 4.3 | [Multi-Channel Alert Dispatcher](t04-Functions/t04-p03-multi-channel-alert-dispatcher/) | `*args` and `**kwargs` | Intermediate |
| 4.4 | [Composable Discount Rules Engine](t04-Functions/t04-p04-composable-discount-rules-engine/) | First-class functions and closures | Intermediate |
| 4.5 | [Resilient Exchange-Rate Client](t04-Functions/t04-p05-resilient-exchange-rate-client/) | Decorators, retries and TTL caching | Hard |

## Function Design Patterns

| Need | Function feature | Example in this topic |
| ---- | ---------------- | --------------------- |
| Safe and clear options | Defaults and keyword-only parameters | Optional conversion fee |
| Return related results | Tuple return value | BMI and category |
| Accept a variable number of values | `*args` and `**kwargs` | Alert recipients and metadata |
| Compose business logic | First-class functions and closures | Discount rule factories |
| Add reusable call behavior | Decorators | Retry and TTL cache |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t04-Functions/t04-p01-forex-currency-converter
uv run forex-currency-converter
```

## Learning Outcomes

- Design safe APIs with default and keyword-only parameters.
- Validate function inputs and return related values together.
- Use variadic arguments to support flexible internal APIs.
- Compose reusable business rules with closures.
- Build testable retry and cache decorators around external calls.

---

# Topic 3 — Comprehensions

Focus: expressing filter, transform and group operations concisely, and
knowing when a generator is the better choice.

## Problems

| # | Problem | Comprehension Focus | Difficulty |
| - | ------- | ------------------- | ---------- |
| 3.1 | [In-Stock Product Listing](t03-comprehensions/t03-p01-in-stock-product-listing/) | List comprehension with filter | Easy |
| 3.2 | [Department-wise Salary Revision](t03-comprehensions/t03-p02-department-wise-salary-revision/) | Dict comprehension for bulk updates | Easy |
| 3.3 | [Suspicious IP Extraction from Server Logs](t03-comprehensions/t03-p03-suspicious-ip-extraction/) | Set and dict comprehensions | Intermediate |
| 3.4 | [Cinema Seat Availability Grid](t03-comprehensions/t03-p04-cinema-seat-availability-grid/) | Nested comprehensions and `zip(*grid)` | Intermediate |
| 3.5 | [Memory-Efficient Revenue Aggregation](t03-comprehensions/t03-p05-memory-efficient-revenue-aggregation/) | Generator expression vs list comprehension | Hard |

## Choosing the Right Form

| Goal | Use | Result |
| ---- | --- | ------ |
| Build a reusable list | List comprehension | Eager `list` |
| Build a mapping | Dict comprehension | Eager `dict` |
| Build a unique collection | Set comprehension | Eager `set` |
| Flatten a 2D structure | Nested comprehension | Single flat result |
| One-pass aggregation | Generator expression | Lazy iterator |

Rule of thumb: use a comprehension when the result is the point; use a
generator expression when the result is consumed once and the data is large.

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t03-comprehensions/t03-p01-in-stock-product-listing
uv run python -m in_stock_products.listing
```

## Learning Outcomes

- Filter and transform records in a single readable expression.
- Build dictionaries from existing mappings without mutating them.
- Deduplicate and count log events with set and dict comprehensions.
- Flatten 2D data and compute row/column aggregates.
- Choose lazy generators to keep memory flat on large inputs.

---

# Topic 2 — List, Tuple, Dict and Set

Focus: choosing the right built-in collection for the job, which is the most
common design decision in everyday Python.

## Problems

| # | Problem | Collection Focus | Difficulty |
| - | ------- | ---------------- | ---------- |
| 2.1 | [Hospital OPD Queue Manager](t02-list-tuple-dict-set/t02-p01-hospital-opd-queue-manager/) | List as a queue; `pop(0)` is O(n) | Easy |
| 2.2 | [Delivery Route Waypoints with Tuples](t02-list-tuple-dict-set/t02-p02-delivery-route-waypoints-with-tuples/) | Tuple immutability and unpacking | Easy |
| 2.3 | [Multi-Warehouse Stock Consolidation](t02-list-tuple-dict-set/t02-p03-multi-warehouse-stock-consolidation/) | Dict merging with `dict.get()` | Intermediate |
| 2.4 | [Social Network Follow Suggestions](t02-list-tuple-dict-set/t02-p04-social-network-follow-suggestions/) | Dict of sets and set difference | Intermediate |
| 2.5 | [Card Fraud Velocity Detector](t02-list-tuple-dict-set/t02-p05-card-fraud-velocity-detector/) | Deque sliding windows and sets | Hard |

## Choosing a Collection

| Need | Collection | Why |
| ---- | ---------- | --- |
| Ordered sequence, fast append | `list` | Simple and cache-friendly |
| Fixed record or coordinate | `tuple` | Immutable, hashable, safe to share |
| Key to value lookup | `dict` | O(1) average lookup by key |
| Unique items and fast membership | `set` | O(1) average membership and set algebra |
| Fast queue / sliding window | `deque` | O(1) append and popleft |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t02-list-tuple-dict-set/t02-p01-hospital-opd-queue-manager
uv run python -m hospital_opd_queue.queue_manager
```

## Learning Outcomes

- Pick a collection based on the operations the problem performs most often.
- Understand the complexity cost of list front operations and the `deque` fix.
- Use tuples for immutable domain values.
- Merge dictionaries safely and report low-stock items.
- Model a small graph with a dict of sets.
- Implement sliding-window fraud rules with per-card state.

---

# Topic 1: Python Syntax, Dynamic Typing and Type Hints

## Overview

This topic covers Python syntax, dynamic typing, control flow, operators,
f-strings and type hints through five practical programming problems.

## Problems Covered

| # | Problem | Description | Concepts |
| - | ------- | ----------- | -------- |
| 1.1 | [Electricity Bill by Tariff Slabs](t01-python-syntax-dynamic-typing-type-hints/t01-p01-electricity-bill-by-tariff-slabs/) | Calculate a bill from consumption slabs, fixed charges and validated input. | Conditions, operators, validation and f-strings |
| 1.2 | [Employee Payslip Generator](t01-python-syntax-dynamic-typing-type-hints/t01-p02-employee-payslip-generator/) | Calculate gross salary, deductions and net salary. | Variables, data types, arithmetic and f-strings |
| 1.3 | [Normalizing Vendor Price Feeds](t01-python-syntax-dynamic-typing-type-hints/t01-p03-normalizing-vendor-price-feeds/) | Normalize vendor prices provided as integers, floats, strings or `None`. | Dynamic typing, type checks, unions and `Decimal` |
| 1.4 | [Type-Safe Courier Rate Calculator](t01-python-syntax-dynamic-typing-type-hints/t01-p04-type-safe-courier-rate-calculator/) | Calculate courier charges by service, weight, zone and insurance. | Type hints, `Literal`, `Decimal` and defaults |
| 1.5 | [Webhook Payload Validator](t01-python-syntax-dynamic-typing-type-hints/t01-p05-webhook-payload-validator-using-type-hints/) | Validate payment webhook payloads with structured types. | `TypedDict`, `Literal`, optional fields and runtime validation |

## Key Learning Outcomes

- Use variables, data types, operators and conditional statements.
- Handle values that arrive in different runtime types.
- Write readable functions with useful type annotations.
- Validate inputs and raise appropriate exceptions.
- Use `Decimal` for accurate monetary calculations.
- Apply mypy, Ruff and Black to improve code quality.

## How to Run

Each problem is an independent `uv` workspace member. Run it from its
directory, for example:

```bash
cd t01-python-syntax-dynamic-typing-type-hints/t01-p01-electricity-bill-by-tariff-slabs
uv run python src/electricity_bill/main.py
```

See each problem's README for its exact module and examples.
