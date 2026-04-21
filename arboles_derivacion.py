from graphviz import Digraph

# ======================================================
# EXPRESION i
# A or ((B and not (B or A)) and true)
# ======================================================

def arbol_i():

    dot = Digraph(comment='Expresion i')

    dot.node('E', 'or')

    dot.node('A', 'A')
    dot.node('AND', 'and')

    dot.edge('E', 'A')
    dot.edge('E', 'AND')

    dot.node('B', 'B')
    dot.node('NOT', 'not')

    dot.edge('AND', 'B')
    dot.edge('AND', 'NOT')

    dot.node('OR', 'or')

    dot.edge('NOT', 'OR')

    dot.node('B2', 'B')
    dot.node('A2', 'A')

    dot.edge('OR', 'B2')
    dot.edge('OR', 'A2')

    dot.node('TRUE', 'true')

    dot.edge('AND', 'TRUE')

    dot.render('arbol_expresion_i', format='png', view=True)


# ======================================================
# EXPRESION ii
# ((A and B) or C) and not A or B
# ======================================================

def arbol_ii():

    dot = Digraph(comment='Expresion ii')

    dot.node('ROOT', 'or')

    dot.node('LEFT', 'and')
    dot.node('B', 'B')

    dot.edge('ROOT', 'LEFT')
    dot.edge('ROOT', 'B')

    dot.node('OR', 'or')
    dot.node('NOTA', 'not')

    dot.edge('LEFT', 'OR')
    dot.edge('LEFT', 'NOTA')

    dot.node('A', 'A')
    dot.node('B2', 'B')

    dot.edge('OR', 'A')
    dot.edge('OR', 'B2')

    dot.node('C', 'C')

    dot.edge('OR', 'C')

    dot.node('A3', 'A')

    dot.edge('NOTA', 'A3')

    dot.render('arbol_expresion_ii', format='png', view=True)


# ======================================================
# EXPRESION iii
# A and (C or B) or not (true and false)
# ======================================================

def arbol_iii():

    dot = Digraph(comment='Expresion iii')

    dot.node('ROOT', 'or')

    dot.node('LEFT', 'and')
    dot.node('RIGHT', 'not')

    dot.edge('ROOT', 'LEFT')
    dot.edge('ROOT', 'RIGHT')

    dot.node('A', 'A')
    dot.node('OR', 'or')

    dot.edge('LEFT', 'A')
    dot.edge('LEFT', 'OR')

    dot.node('C', 'C')
    dot.node('B', 'B')

    dot.edge('OR', 'C')
    dot.edge('OR', 'B')

    dot.node('ANDF', 'and')

    dot.edge('RIGHT', 'ANDF')

    dot.node('TRUE', 'true')
    dot.node('FALSE', 'false')

    dot.edge('ANDF', 'TRUE')
    dot.edge('ANDF', 'FALSE')

    dot.render('arbol_expresion_iii', format='png', view=True)


# ======================================================
# EJECUTAR TODOS
# ======================================================

arbol_i()
arbol_ii()
arbol_iii()