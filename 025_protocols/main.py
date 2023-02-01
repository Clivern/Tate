# 025. Protocols
#
# Structural typing with typing.Protocol, runtime_checkable, and how it differs from
# abstract base classes (ABCs) that need explicit inheritance.
#
# Run: python 025_protocols/main.py

# --- protocol ---
from typing import Protocol, runtime_checkable


@runtime_checkable
class Closeable(Protocol):
    def close(self) -> None: ...


class File:
    def close(self) -> None:
        print("file closed")


class Socket:
    def close(self) -> None:
        print("socket closed")


# File and Socket never inherit from Closeable. They only need a matching close().
def shutdown(item: Closeable) -> None:
    item.close()


shutdown(File())
shutdown(Socket())


# --- runtime checks ---
# @runtime_checkable allows isinstance(); without it, the call raises TypeError.
print(isinstance(File(), Closeable), isinstance(object(), Closeable))


# isinstance checks only that the method exists, not its signature.
class Odd:
    def close(self, force: bool) -> None:
        print("odd closed", force)


print(isinstance(Odd(), Closeable))


# --- abc ---
from abc import ABC, abstractmethod


class Writer(ABC):
    @abstractmethod
    def write(self, text: str) -> None: ...


class Console(Writer):
    def write(self, text: str) -> None:
        print("console:", text)


class Plain:
    def write(self, text: str) -> None:
        print("plain:", text)


print(isinstance(Console(), Writer), isinstance(Plain(), Writer))

try:
    Writer()
except TypeError as e:
    print("error:", type(e).__name__)

# register() makes an unrelated class count as a Writer without changing it.
Writer.register(Plain)
print(isinstance(Plain(), Writer))


# --- choose ---
# Use a Protocol when you accept objects you don't control (third-party classes,
# duck-typed values). Use an ABC when subclasses should share behavior or an
# explicit contract.
def flush_all(writers: list[Writer]) -> None:
    for w in writers:
        w.write("flush")


flush_all([Console(), Plain()])
