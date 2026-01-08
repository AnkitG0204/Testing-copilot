#!/usr/bin/env python

"""
This module is used to create calculations functions such as addition, subtraction, multiplication, and division.
This module will also be invoked as a command line script using click.
"""

import click

def add(a, b):
    """
    This function adds two numbers.
    """
    return a + b

def subtract(a, b):
    """
    This function subtracts two numbers.
    """
    return a - b

def multiply(a, b):
    """
    This function multiplies two numbers.
    """
    return a * b

def divide(a, b):
    """
    This function divides two numbers.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

#build a click group
@click.group()
def cli():
    """
    This is a calculator app.
    """

#build a click command    
@cli.command("add")
@click.argument('a', type=float)
@click.argument('b', type=float)
def add_command(a, b):
    """
    This function adds two numbers.
    """
    #invoke the add function with colored output from click
    click.echo(click.style(str(add(a, b)), fg='green'))

#build a click command
@cli.command("subtract")
@click.argument('a', type=float)
@click.argument('b', type=float)
def subtract_command(a, b):
    """
    This function subtracts two numbers.
    """
    #invoke the subtract function with colored output from click
    click.echo(click.style(str(subtract(a, b)), fg='blue'))

#build a click command
@cli.command("multiply")
@click.argument('a', type=float)
@click.argument('b', type=float)
def multiply_command(a, b):
    """
    This function multiplies two numbers.
    """
    #invoke the multiply function with colored output from click
    click.echo(click.style(str(multiply(a, b)), fg='yellow'))

#build a click command
@cli.command("divide")
@click.argument('a', type=float)
@click.argument('b', type=float)
def divide_command(a, b):
    """
    This function divides two numbers.
    """
    #invoke the divide function with colored output from click
    try:
        click.echo(click.style(str(divide(a, b)), fg='red'))
    except ValueError as e: 
        click.echo(e)

if __name__ == "__main__":
    cli()