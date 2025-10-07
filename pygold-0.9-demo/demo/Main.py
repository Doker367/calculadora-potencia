#!/usr/bin/env python
#Boa:PyApp:main

modules ={'Action': [0, '', 'Action.py'],
 'Consts': [0, '', 'Consts.py'],
 'EnumHelper': [0, '', 'EnumHelper.py'],
 'GrammarReader': [0, '', 'GrammarReader.py'],
 'LookAheadReader': [0, '', 'LookAheadReader.py'],
 'Parser': [0, '', 'Parser.py'],
 'PyIDL': [0, '', 'PyIDL.py'],
 'Reduction': [0, '', 'Reduction.py'],
 'Rule': [0, '', 'Rule.py'],
 'Symbol': [0, '', 'Symbol.py'],
 'Token': [0, '', 'Token.py'],
 'TokenStack': [0, '', 'TokenStack.py']}

import math

import pygold
# --- Constantes RULE_ asumidas para tu gramática ---
# Estas son solo marcadores de posición. Debes reemplazarlas con las
# constantes reales generadas por el GOLD Parser Builder para tu gramática.
RULE_EXPRESSION_PLUS_MULTEXP = 100 # <Expression> ::= <Expression> '+' <Mult Exp>
RULE_EXPRESSION_MINUS_MULTEXP = 101 # <Expression> ::= <Expression> '-' <Mult Exp>
RULE_EXPRESSION_TO_MULTEXP = 102 # <Expression> ::= <Mult Exp>

RULE_MULTEXP_TIMES_NEGATEEXP = 103 # <Mult Exp> ::= <Mult Exp> '*' <Negate Exp>
RULE_MULTEXP_DIV_NEGATEEXP = 104 # <Mult Exp> ::= <Mult Exp> '/' <Negate Exp>
RULE_MULTEXP_TO_NEGATEEXP = 105 # <Mult Exp> ::= <Negate Exp>

RULE_NEGATEEXP_MINUS_POWEREXP = 106 # <Negate Exp> ::= '-' <Power Exp>
RULE_NEGATEEXP_TO_POWEREXP = 107 # <Negate Exp> ::= <Power Exp>

RULE_POWEREXP_CARET_POWEREXP = 108 # <Power Exp> ::= <Value> '^' <Power Exp>
RULE_POWEREXP_TO_VALUE = 109 # <Power Exp> ::= <Value>

RULE_VALUE_ENTERO = 110 # <Value> ::= ENTERO (handled by SYMBOL_NUMBER)
RULE_VALUE_DECIMAL = 111 # <Value> ::= DECIMAL (handled by SYMBOL_NUMBER)
RULE_VALUE_PARENTHESIZED_EXPRESSION = 112 # <Value> ::= '(' <Expression> ')'
RULE_VALUE_LOG_EXPRESSION = 113 # <Value> ::= 'log' '(' <Expression> ')'
# --- Fin de las constantes RULE_ asumidas ---

from simplecalculator import *

## input tokens will be collected in 'input' string
input = ''
## dictionary of external symbols for calculator
## you may add varailables and function to it that
## can be used in calculator's expressions
externals = {}

def onToken(parser, token):
    ## - use token.data to extract token's string
    ## - use token.index to determine it's type
    global input
    input += token.data

    if token.index == SYMBOL_NUMBER:
        ## if token is a number convert string to float
        token.data = float(token.data)

def onReduction(parser, reduction, tokens):
    ## - use tokens[n].data to extract underlaying data
    ## - use reduction.data to pass result
    ##   it will be available as token[n].data on higher tree levels
    ## - use reduction.data.rule.index to determine which rule is reduced

    global externals
    rule = reduction.data.rule.index

    # --- Reglas de tu gramática ---

    # <Expression> ::= <Expression> '+' <Mult Exp>
    if rule == RULE_EXPRESSION_PLUS_MULTEXP:
        reduction.data = tokens[0].data + tokens[2].data

    # <Expression> ::= <Expression> '-' <Mult Exp>
    elif rule == RULE_EXPRESSION_MINUS_MULTEXP:
        reduction.data = tokens[0].data - tokens[2].data

    # <Mult Exp> ::= <Mult Exp> '*' <Negate Exp>
    elif rule == RULE_MULTEXP_TIMES_NEGATEEXP:
        reduction.data = tokens[0].data * tokens[2].data

    # <Mult Exp> ::= <Mult Exp> '/' <Negate Exp>
    elif rule == RULE_MULTEXP_DIV_NEGATEEXP:
        reduction.data = tokens[0].data / tokens[2].data

    # <Negate Exp> ::= '-' <Power Exp>
    elif rule == RULE_NEGATEEXP_MINUS_POWEREXP:
        reduction.data = -tokens[1].data

    # <Power Exp> ::= <Value> '^' <Power Exp>
    elif rule == RULE_POWEREXP_CARET_POWEREXP:
        reduction.data = tokens[0].data ** tokens[2].data

    # <Value> ::= '(' <Expression> ')'
    elif rule == RULE_VALUE_PARENTHESIZED_EXPRESSION:
        reduction.data = tokens[1].data

    # <Value> ::= 'log' '(' <Expression> ')'
    elif rule == RULE_VALUE_LOG_EXPRESSION:
        reduction.data = math.log(tokens[2].data)

    # --- Reglas transparentes (pasan el valor del primer token) ---
    # <Expression> ::= <Mult Exp>
    elif rule == RULE_EXPRESSION_TO_MULTEXP:
        reduction.data = tokens[0].data
    # <Mult Exp> ::= <Negate Exp>
    elif rule == RULE_MULTEXP_TO_NEGATEEXP:
        reduction.data = tokens[0].data
    # <Negate Exp> ::= <Power Exp>
    elif rule == RULE_NEGATEEXP_TO_POWEREXP:
        reduction.data = tokens[0].data
    # <Power Exp> ::= <Value>
    elif rule == RULE_POWEREXP_TO_VALUE:
        reduction.data = tokens[0].data
    # <Value> ::= ENTERO
    elif rule == RULE_VALUE_ENTERO:
        reduction.data = tokens[0].data
    # <Value> ::= DECIMAL
    elif rule == RULE_VALUE_DECIMAL:
        reduction.data = tokens[0].data

    else:
        ## para otras reglas, simplemente pasa los datos al árbol de análisis
        ## no es seguro, pero en este caso todas las 'otras reglas' son transparentes
        reduction.data = tokens[0].data

def main():
    global input
    externals['alfa'] = 7
    externals['sin'] = math.sin
    externals['cos'] = math.cos
    externals['log'] = math.log # Añadido para el logaritmo natural

    ## Yes, I'm using windows-1250 codepage
    ## for this moment Unicode is *NOT* supported so you
    ## have to specify codepage, use 'utf-8' if you're not
    ## sure which you should use
    p = pygold.Parser('calculadora.cgt', 'windows-1250')

    result = p.parse()
    p.close()
    print('%s = %f' % (input, result))

    p.openText('2+3*7/sin(cos(alfa*4)+5)')
    input = ''
    result = p.parse()
    p.close()
    print('%s = %f' % (input, result))

if __name__ == '__main__':
    main()
