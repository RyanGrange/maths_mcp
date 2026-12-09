#!/usr/bin/env python3

"""Math MCP Server Endpoints with Division by Zero Error Handling."""

import math
from fastmcp import FastMCP
from typeguard import typechecked
from typing import Optional

mcp = FastMCP()


@mcp.tool
@typechecked
def add_arithmetic(a: float, b: float) -> Optional[float]:
    """
    Add two numbers and return type-safe result.

    Args:
        a: First operand (int or float)
        b: Second operand (int or float)

    Returns:
        Sum of the two operands as either int or float

    Raises:
        TypeError: If any operand is not numeric
    """

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numeric (int or float)")

    return a + b


@mcp.tool
@typechecked
def subtract_arithmetic(a: float, b: float) -> Optional[float]:
    """
    Subtract two numbers and return type-safe result.

    Args:
        a: First operand (int or float)
        b: Second operand (int or float)

    Returns:
        Difference of the two operands as either int or float

    Raises:
        TypeError: If any operand is not numeric
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numeric (int or float)")

    return a - b


@mcp.tool
@typechecked
def multiply_arithmetic(a: float, b: float) -> Optional[float]:
    """
    Multiply two numbers and return type-safe result.

    Args:
        a: First operand (int or float)
        b: Second operand (int or float)

    Returns:
        Product of the two operands as either int or float

    Raises:
        TypeError: If any operand is not numeric
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numeric (int or float)")

    return float(a * b)


@mcp.tool
@typechecked
def divide_arithmetic(a: float, b: float) -> Optional[float]:
    """
    Perform division with zero check and error handling.

    Args:
        a: The dividend
        b: The divisor

    Returns:
        The result of a / b, or None if division by zero is detected

    Raises:
        TypeError: If either argument is not numeric
        ValueError: If expression parsing fails
        ZeroDivisionError: If division by zero occurs
    """

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numeric (int or float)")

    # Check for zero divisor first
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed")

    return a / b


@mcp.tool
@typechecked
def gcd(a: int, b: int) -> int:
    """Calculate greatest common divisor of two numbers using Euclidean algorithm."""
    while b:
        a, b = b, a % b
    return abs(a)


@mcp.tool
@typechecked
def lcm(a: int, b: int) -> int:
    """Calculate least common multiple of two numbers."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


@mcp.tool
@typechecked
def factorial(n: int) -> int:
    """Calculate factorial of a number."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    return math.factorial(n)


@mcp.tool
@typechecked
def power(base: float, exponent: float) -> float:
    """Calculate power of a number."""
    return math.pow(base, exponent)


@mcp.tool
@typechecked
def sqrt(n: float) -> float:
    """Calculate square root of a number."""
    if n < 0:
        raise ValueError("Square root is not defined for negative numbers")
    return math.sqrt(n)


if __name__ == "__main__":
    mcp.run()
