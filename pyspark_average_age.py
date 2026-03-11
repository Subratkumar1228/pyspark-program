from pyspark import SparkContext

sc = SparkContext("local","NameAgeExample")

data = [
("Alice",25),
("Bob",30),
("Alice",35),
("Bob",40),
("Charlie",20)
]

rdd = sc.parallelize(data)

mapped = rdd.map(lambda x: (x[0], (x[1],1)))

reduced = mapped.reduceByKey(lambda a,b: (a[0]+b[0], a[1]+b[1]))

average = reduced.mapValues(lambda x: x[0]/x[1])

print(average.collect())
