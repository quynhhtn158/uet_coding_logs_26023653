def sum_scores_by_course(records):
  d ={}
  for course, score in records:
    d[course] = d.get(course,0) + score
  return d
  print(d)
  