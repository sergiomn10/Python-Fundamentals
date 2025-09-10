
# Recibir de forma dinamica el nombre,  año de nacimiento, correo, y contraseña

"""
    Nombre: Sergio
    Email: sergio@correo.com
    Tendras 55 en el 2050
    Tu password es : ***
"""



name = input('Cual es tu nombre?')
age_year = input('Cual es tu año de nacimiento?')
email = input('Cual es tu email?')
password = input('Cual es tu contraseña?')


pass_count = len(password)
print(f'''
      Nombre: {name} 
      Email: {email} 
      Tendras {2050 - int(age_year)} en el año 2050  
      Tu password es: {'*' * pass_count}''')