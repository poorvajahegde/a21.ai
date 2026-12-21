#!/usr/bin/env python3
"""
Temperature conversion utilities.

This module provides functions to convert temperatures between Celsius, Fahrenheit, and Kelvin.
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

def celsius_to_kelvin(c):
    """Convert Celsius to Kelvin.

    Args:
        c (float): Temperature in Celsius

    Returns:
        float: Temperature in Kelvin
    """
    return c + 273.15


if __name__ == "__main__":
    # Example conversions
    celsius_temp = 25
    fahrenheit_temp = 77
    
    print(f"{celsius_temp}°C = {celsius_to_fahrenheit(celsius_temp)}°F")
    print(f"{fahrenheit_temp}°F = {fahrenheit_to_celsius(fahrenheit_temp)}°C")
    print(f"{celsius_temp}°C = {celsius_to_kelvin(celsius_temp)}K")