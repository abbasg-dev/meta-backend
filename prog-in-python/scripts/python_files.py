try:
  with open('sample/newfile.txt', 'w') as file:
    file.writelines(['\nThis is a new file created!', '\nThis is another line to be added.'])
except FileNotFoundError as e:
  print('ERROR', e)
