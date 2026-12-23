#!/usr/bin/env python3
"""
Temperature conversion utilities.

This module provides functions to convert temperatures between Celsius and Fahrenheit.
"""

def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit.

    Args:
        c (float): Temperature in Celsius

    Returns:
        float: Temperature in Fahrenheit
    """
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    """Convert Fahrenheit to Celsius.

    Args:
        f (float): Temperature in Fahrenheit

    Returns:
        float: Temperature in Celsius
    """
    return (f - 32) * 5/9
