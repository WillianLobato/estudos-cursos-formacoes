"""
Etapa 1
Neste workshop, você praticará o uso dos métodos de string do Python.

Comece criando uma variável chamada emaile atribua a ela a string alice.johnson@company.com.
"""

email = "alice.johnson@company.com"

"""
Etapa 2
Lembre-se de um workshop anterior que você pode usar uma f-string para incluir uma variável dentro de uma string, escrevendo um fantes das aspas de abertura e envolvendo a variável em {}.

Aqui está um lembrete de como funciona:

name = 'Alice'
print(f'Hello, {name}')  # Hello, Alice
Agora, imprima emailde forma que a saída seja: Email: alice.johnson@company.com.
"""

email = "alice.johnson@company.com"
print(f"Email: {email}")

"""
Etapa 3
Às vezes, você pode querer encontrar a posição de um caractere específico dentro de uma string. O Python fornece um método integrado .find()para essa finalidade. Ele retorna um número inteiro que representa o índice (posição) da primeira ocorrência da substring fornecida.

Aqui está um exemplo:

text = 'hello'
print(text.find('e'))  # 1
Agora, chame o .find()método emaile passe-o '@'para encontrar a posição do sinal de arroba na emailstring. Atribua o resultado a uma variável chamada at_position.

Em seguida, imprima at_positionde forma que a saída seja: Position of @: 13.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

"""
Etapa 4
Agora que você sabe a posição do caractere @no e-mail, pode extrair o nome de usuário, que está localizado antes do @caractere.

No workshop anterior, você extraiu uma parte de uma string usando fatiamento. Para relembrar, a sintaxe é:

text = 'hello world'
print(text[:5])  # hello
Use o fatiamento emailpara extrair tudo antes de at_position, e armazene o resultado em uma variável chamada username.

Em seguida, imprima usernamede forma que a saída seja exibida como Username: alice.johnson.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

"""
Etapa 5
Você pode verificar se uma substring existe dentro de uma string usando a inpalavra-chave. Ela retorna verdadeiro Truese a substring existir e Falsefalso caso contrário. Aqui está um exemplo:

sentence = 'I love Python'
print('Python' in sentence) # True
print('Java' in sentence) # False
Crie uma variável chamada has_atque verifique se o caractere @está em email.

Em seguida, imprima has_atde forma que a saída seja: Has @ symbol: True.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

"""
Etapa 6
Crie outra variável chamada has_comque verifique se .comestá em email.

Em seguida, imprima has_comde forma que a saída seja: Has .com: True.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

"""
Etapa 7
Os dados do mundo real costumam ser confusos, com espaços extras e inconsistências no uso de maiúsculas e minúsculas.

Crie uma variável messy_namee atribua a ela a string sARaH dAViscom dois espaços em branco no início e dois espaços em branco no final.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "

"""
Etapa 8
Imprima messy_namede forma que a saída seja exibida da seguinte maneira:

Original name: '  sARaH dAVis  '
Inclua as aspas simples em torno do nome para que os espaços iniciais e finais fiquem visíveis. Você corrigirá isso nas próximas etapas.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

"""
Etapa 9
O .title()método capitaliza a primeira letra de cada palavra. Aqui está um exemplo:

lowercase = 'hello world'
title_case = lowercase.title()
print(title_case)  # Output: Hello World
Crie uma variável chamada clean_namee atribua a ela o resultado da chamada .title()em messy_name.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.title()

"""
Etapa 10
O .strip()método remove espaços em branco de ambas as extremidades de uma string.

messy = '  hello world  '
clean = messy.strip()
print(clean)  # Output: hello world
Você pode encadear `remove` .strip()e .title()`caps` para remover espaços em branco das extremidades de uma string e colocar a primeira letra de cada palavra em maiúscula. Cada método opera sobre o resultado da chamada anterior. Aqui, `remove` .title()opera sobre a string retornada por .strip()`caps`.

messy = '  hello world  '
clean = messy.strip().title()
print(clean)  # Output: Hello World
Atualize o valor de clean_namepara chamar .strip()antes messy_namede .title().

Em seguida, imprima clean_namede forma que a saída seja exibida como Cleaned name: 'Sarah Davis'.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

"""Etapa 11
O .lower()método converte todos os caracteres de uma string para minúsculas. Isso é útil para normalizar endereços de e-mail.

upperGreet = 'HELLO WORLD'
lowerGreet = upperGreet.lower()
print(lowerGreet)  # Output: hello world
Você pode chamar ambos .strip()os .lower()métodos em uma string desta forma:

messy = '  HELLO WORLD  '
clean = messy.strip().lower()
print(clean)  # Output: hello world
Crie uma variável messy_emaile atribua a ela a string SARAH.DAVIS@COMPANY.COMcom dois espaços em branco no início e dois espaços em branco no final.

Além disso, chame .strip().lower()a função messy_emaile atribua o resultado a uma variável clean_email.

Em seguida, imprima ambos para que a saída seja:

Original email: '  SARAH.DAVIS@COMPANY.COM  '
Cleaned email: 'sarah.davis@company.com'
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

"""
Etapa 12
O .upper()método converte todos os caracteres para maiúsculas. Isso é útil para crachás ou títulos:

name = 'sarah davis'
badge = name.upper()
print(badge)  # Output: SARAH DAVIS
Crie uma variável chamada name_badgee atribua a ela o resultado da chamada do .upper()método em clean_name.

Em seguida, imprima name_badgede forma que a saída seja: Name badge: SARAH DAVIS.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

"""
Etapa 13
Você já usou .find()fatiamento na emailvariável. Agora você usará a mesma técnica em clean_email.

Encontre a posição do @caractere em clean_emaile armazene-a em at_pos. Em seguida, use fatiamento para extrair tudo o que veio antes @e armazene em email_user.

Em seguida, imprima clean_emailde email_userforma que a saída seja exibida da seguinte maneira:

Email: sarah.davis@company.com
Username: sarah.davis
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")


"""
Etapa 13
O .capitalize()método retorna uma nova string com o primeiro caractere em maiúscula e todos os outros caracteres em minúscula. Ao contrário de `let` .title(), que coloca a primeira letra de cada palavra em maiúscula, .capitalize()`let` coloca apenas a primeira letra de toda a string em maiúscula.

text = 'hello WORLD'

print(text.title()) # Hello World
print(text.capitalize()) # Hello world
Crie uma variável job_titlee atribua a ela a string sOFTWARE ENGINEER. Em seguida, crie uma variável clean_titlee atribua a ela o resultado da chamada .capitalize()de job_title.

Em seguida, imprima clean_titlede forma que a saída seja: Job title: Software engineer.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

job_title = "sOFTWARE ENGINEER"
clean_title = job_title.capitalize()
print(f"Job title: {clean_title}")

"""
Etapa 14
O .replace(old, new)método substitui cada ocorrência da substring oldpor outra new. Você também pode encadeá-lo com outros métodos. Por exemplo:

text = 'john.doe'
name = text.replace('.', ' ').title()
print(name)  # Output: John Doe
Substitua .por um único espaço em email_user, e então chame .title()o resultado. Atribua o resultado a uma variável chamada display_name.

Em seguida, imprima display_namede forma que a saída seja: Display name: Sarah Davis.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

"""
Etapa 15
Você também pode usar .replace()para remover caracteres indesejados. Por exemplo, para remover hífens de um número de telefone:

phone = '456-147'
clean = phone.replace('-', '')
print(clean)  # Output: 456147
Crie uma variável phonee atribua a ela a string 123-456-7890. Em seguida, substitua -por uma string vazia e atribua o resultado a uma variável chamada phone_clean.

Em seguida, imprima ambos para que a saída seja:

Phone with dashes: 123-456-7890
Phone without dashes: 1234567890
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

"""
Etapa 16
O .split(separator)método divide uma string em uma lista de substrings em cada ocorrência de separator. Por exemplo:

fruits = 'apple, banana, cherry'
parts = fruits.split(', ')
print(parts)  # Output: ['apple', 'banana', 'cherry']
Crie uma variável full_addresse atribua a ela a string 123 Main Street, Springfield, IL. Em seguida, crie um address_partsnovo caractere dividindo a string por uma vírgula seguida de um único espaço.

Em seguida, imprima address_partsde forma que a saída seja exibida como Address parts: ['123 Main Street', 'Springfield', 'IL'].
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

"""
Etapa 17
O .join(list)método é o oposto de .split(). Ele une uma lista de strings em uma única string usando um separador. Por exemplo:

parts = ['apple', 'banana', 'cherry']
joined = ' - '.join(parts)
print(joined)  # Output: apple - banana - cherry
Junte os elementos de address_partscom um |caractere cercado por espaços e atribua o resultado a uma variável chamada rejoined.

Em seguida, imprima rejoinedde forma que a saída seja: Rejoined: 123 Main Street | Springfield | IL.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

rejoined = " | ".join(address_parts)
print(f"Rejoined: {rejoined}")

"""
Etapa 18
Às vezes você precisa verificar como uma string começa. O Python fornece um método .startswith()para isso. Ele retorna verdadeiro Truese a string começa com um determinado prefixo; caso contrário, retorna falso False.

Aqui está um exemplo:

code = 'EMP-001'
print(code.startswith('EMP')) # True
print(code.startswith('001')) # False
Crie uma variável employee_codee atribua a ela a string EMP-2024-SD. Em seguida, crie uma starts_with_empvariável que verifique se employee_codecomeça com EMP.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

rejoined = " | ".join(address_parts)
print(f"Rejoined: {rejoined}")

employee_code = "EMP-2024-SD"
starts_with_emp = employee_code.startswith("EMP")

"""
Etapa 19
Você também pode precisar verificar como uma string termina. O Python fornece um .endswith()método para isso. Ele retorna verdadeiro Truese a string termina com o sufixo fornecido e Falsefalso caso contrário.

Aqui está um exemplo:

code = 'EMP-001'
print(code.endswith('EMP')) # False
print(code.endswith('001')) # True
Crie uma variável ends_with_comque verifique se clean_emailtermina com .com.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

rejoined = " | ".join(address_parts)
print(f"Rejoined: {rejoined}")

employee_code = "EMP-2024-SD"
starts_with_emp = employee_code.startswith("EMP")
ends_with_com = clean_email.endswith(".com")

"""
Etapa 20
Agora imprima employee_code, starts_with_emp, clean_email, e ends_with_comde forma que a saída seja:

Code: EMP-2024-SD
Starts with EMP: True
Clean email: sarah.davis@company.com
Ends with .com: True
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

rejoined = " | ".join(address_parts)
print(f"Rejoined: {rejoined}")

employee_code = "EMP-2024-SD"
starts_with_emp = employee_code.startswith("EMP")
ends_with_com = clean_email.endswith(".com")

"""
Etapa 21
O .count(substring)método retorna o número de ocorrências não sobrepostas de uma substring em uma string. Por exemplo:

text = 'banana'
print(text.count('a'))  # Output: 3
Crie duas variáveis ​​chamadas `a` dot_counte ` dash_countb`. dot_count`a` deve contar quantos .caracteres aparecem em `b` clean_email, e dash_count`b` deve contar quantos -caracteres aparecem em `c` employee_code.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

rejoined = " | ".join(address_parts)
print(f"Rejoined: {rejoined}")

employee_code = "EMP-2024-SD"
starts_with_emp = employee_code.startswith("EMP")
ends_with_com = clean_email.endswith(".com")

print(f"Code: {employee_code}")
print(f"Starts with EMP: {starts_with_emp}")
print(f"Clean email: {clean_email}")
print(f"Ends with .com: {ends_with_com}")

dot_count = clean_email.count(".")
dash_count = employee_code.count("-")

"""
Etapa 22
Agora imprima dot_countde dash_countforma que a saída seja:

Dots in email: 2
Dashes in code: 2
Com isso, seu workshop sobre validação de perfis de funcionários está concluído!
"""

email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

rejoined = " | ".join(address_parts)
print(f"Rejoined: {rejoined}")

employee_code = "EMP-2024-SD"
starts_with_emp = employee_code.startswith("EMP")
ends_with_com = clean_email.endswith(".com")

print(f"Code: {employee_code}")
print(f"Starts with EMP: {starts_with_emp}")
print(f"Clean email: {clean_email}")
print(f"Ends with .com: {ends_with_com}")

dot_count = clean_email.count(".")
dash_count = employee_code.count("-")

print(f"Dots in email: {dot_count}")
print(f"Dashes in code: {dash_count}")

"""
Etapa 22
Você também pode verificar se uma string está em maiúsculas ou minúsculas usando alguns métodos fornecidos pelo Python.

O .isupper()método retorna verdadeiro Truese a string tiver pelo menos uma letra e todas as suas letras forem maiúsculas. Caso contrário, retorna falso False. Caracteres que não sejam letras, como números e símbolos, são ignorados.

Aqui está um exemplo:

Código de exemplo
print('EMP-001'.isupper()) # True
print('Emp-001'.isupper()) # False
print('emp-001'.isupper()) # False
print('001'.isupper()) # False
Crie uma variável chamada badge_is_uppere atribua a ela o resultado da chamada .isupper()em name_badge.

Em seguida, imprima badge_is_upperde forma que a saída seja: Badge is uppercase: True.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

job_title = "sOFTWARE ENGINEER"
clean_title = job_title.capitalize()
print(f"Job title: {clean_title}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

rejoined = " | ".join(address_parts)
print(f"Rejoined: {rejoined}")

employee_code = "EMP-2024-SD"
starts_with_emp = employee_code.startswith("EMP")
ends_with_com = clean_email.endswith(".com")

print(f"Code: {employee_code}")
print(f"Starts with EMP: {starts_with_emp}")
print(f"Clean email: {clean_email}")
print(f"Ends with .com: {ends_with_com}")

badge_is_upper = name_badge.isupper()
print(f"Badge is uppercase: {badge_is_upper}")

"""
Etapa 23
O .islower()método funciona da mesma forma para letras minúsculas. Ele retorna verdadeiro Truese a string tiver pelo menos uma letra e todas as suas letras forem minúsculas. Caso contrário, retorna falso False.

Código de exemplo
print('sarah.davis'.islower()) # True
print('Sarah.Davis'.islower()) # False
print('SARAH.DAVIS'.islower()) # False
Crie uma variável chamada email_is_lowere atribua a ela o resultado da chamada .islower()em clean_email.

Em seguida, imprima email_is_lowerde forma que a saída seja: Email is lowercase: True.
"""
email = "alice.johnson@company.com"
print(f"Email: {email}")

at_position = email.find("@")
print(f"Position of @: {at_position}")

username = email[:at_position]
print(f"Username: {username}")

has_at = "@" in email
print(f"Has @ symbol: {has_at}")

has_com = ".com" in email
print(f"Has .com: {has_com}")

messy_name = "  sARaH dAVis  "
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = "  SARAH.DAVIS@COMPANY.COM  "
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f"Name badge: {name_badge}")

job_title = "sOFTWARE ENGINEER"
clean_title = job_title.capitalize()
print(f"Job title: {clean_title}")

at_pos = clean_email.find("@")
email_user = clean_email[:at_pos]

print(f"Email: {clean_email}")
print(f"Username: {email_user}")

display_name = email_user.replace(".", " ").title()
print(f"Display name: {display_name}")

phone = "123-456-7890"
phone_clean = phone.replace("-", "")
print(f"Phone with dashes: {phone}")
print(f"Phone without dashes: {phone_clean}")

full_address = "123 Main Street, Springfield, IL"
address_parts = full_address.split(", ")
print(f"Address parts: {address_parts}")

rejoined = " | ".join(address_parts)
print(f"Rejoined: {rejoined}")

employee_code = "EMP-2024-SD"
starts_with_emp = employee_code.startswith("EMP")
ends_with_com = clean_email.endswith(".com")

print(f"Code: {employee_code}")
print(f"Starts with EMP: {starts_with_emp}")
print(f"Clean email: {clean_email}")
print(f"Ends with .com: {ends_with_com}")

badge_is_upper = name_badge.isupper()
print(f"Badge is uppercase: {badge_is_upper}")

email_is_lower = clean_email.islower()
print(f"Email is lowercase: {email_is_lower}")
