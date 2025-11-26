# Interface Segregation Principle (ISP)

## Overview

This project demonstrates the **Interface Segregation Principle**, one of the five SOLID principles of object-oriented design. ISP states that clients should not be forced to depend on interfaces they do not use.

## What is the Interface Segregation Principle?

The Interface Segregation Principle means:
- **Break down large interfaces** into smaller, more specific ones
- **Clients implement only what they need** - no forced empty methods
- **Each interface has a single, well-defined purpose**

## Project Structure

### Files

- **`ISP.py`** - ✅ Good example following ISP
- **`WITHOUT ISP.py`** - ❌ Bad example violating ISP

## Code Comparison

### ❌ WITHOUT ISP (Anti-pattern)

```python
# One monolithic interface with everything
class Worker(ABC):
    @abstractmethod
    def work(self):
        pass
    
    @abstractmethod
    def eat(self):
        pass
    
    @abstractmethod
    def sleep(self):
        pass
    
    @abstractmethod
    def take_break(self):
        pass
```

**Problems:**
- `Robot` is forced to implement `eat()`, `sleep()`, and `take_break()` even though it doesn't need them
- Creates useless empty methods that do nothing
- Violates the principle of least privilege
- Makes the code harder to maintain and understand

### ✅ WITH ISP (Best Practice)

```python
# Tiny focused interfaces
class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass

class Sleepable(ABC):
    @abstractmethod
    def sleep(self):
        pass

class Breakable(ABC):
    @abstractmethod
    def take_break(self):
        pass
```

**Benefits:**
- `Human` implements all interfaces it actually uses
- `Robot` implements only `Workable` - no unnecessary methods
- Each interface has a single responsibility
- Code is cleaner, more maintainable, and more intuitive

## Key Takeaways

1. **Segregate interfaces**: Create many specific interfaces instead of one fat interface
2. **Single Responsibility**: Each interface should represent one capability
3. **No forced implementations**: Classes implement only what they need
4. **Better flexibility**: Easy to add new implementations without bloating existing code

## Real-World Examples

- UI frameworks: `Clickable`, `Scrollable`, `Draggable` instead of one `UIElement`
- Payment systems: `Payable`, `Refundable`, `Cancelable` instead of one `Transaction`
- Database: `Readable`, `Writable`, `Deletable` instead of one `Database`

## How to Run

```bash
python ISP.py
python "WITHOUT ISP.py"
```

## Related SOLID Principles

- **S** - Single Responsibility Principle
- **O** - Open/Closed Principle
- **L** - Liskov Substitution Principle
- **I** - **Interface Segregation Principle** ⭐ (this project)
- **D** - Dependency Inversion Principle

---

*Learn more about SOLID principles at: https://en.wikipedia.org/wiki/SOLID*
