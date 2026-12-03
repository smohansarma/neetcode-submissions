def flattenarr(arr):
  flatten=[]

  def process(element):
    if isinstance(element,list):
      for item in element:
        process(item)

    else:
      flatten.append(element)
  process(arr)
  print(flatten)
flattenarr(arr=[1,2,[3,[4,5]]])
