import graphviz
# Make a top to bottom undirectred graph
dot = graphviz.Graph(comment='Related Tree', engine='neato', format='png')
dot.node("C", "Common Ancestry")
dot.node("1", "Ancestry 1")
dot.node("2", "Ancestry 2")

dot.edges(["C1", "C2"])

