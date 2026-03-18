import sender_stand_request
import data


# esta función cambia los valores en el parámetro "firstName"
def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body


# Función de prueba positiva
def positive_assert(first_name):
    # El cuerpo de la solicitud actualizada se guarda en la variable user_body
    user_body = get_user_body(first_name)

    # El resultado de la solicitud para crear un/a nuevo/a usuario/a
    user_response = sender_stand_request.post_new_user(user_body)

    # Comprueba si el código de estado es 201
    assert user_response.status_code == 201

    # Comprueba que el campo authToken está en la respuesta
    assert user_response.json()["authToken"] != ""

    # Obtener la tabla users
    users_table_response = sender_stand_request.get_users_table()

    # String que debe estar en la tabla
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
               + user_body["address"] + ",,," + user_response.json()["authToken"]

    # Verifica que el usuario exista y no esté duplicado
    assert users_table_response.text.count(str_user) == 1

def negative_assert_symbol(first_name):
    # Crear body con el nombre inválido
    user_body = get_user_body(first_name)

    # Enviar request
    response = sender_stand_request.post_new_user(user_body)

    # Validar código HTTP
    assert response.status_code == 400

    # Validar body
    assert response.json()["code"] == 400

    assert response.json()["message"] == \
        "Has introducido un nombre de usuario no válido. El nombre solo puede contener letras del alfabeto latino, la longitud debe ser de 2 a 15 caracteres."

def negative_assert_no_firstname(user_body):
    # Enviar request
    response = sender_stand_request.post_new_user(user_body)

    # Validar código HTTP
    assert response.status_code == 400

    # Validar body
    assert response.json()["code"] == 400

    assert response.json()["message"] == \
        "No se han aprobado todos los parámetros requeridos"

# Test que usa la función
def test_create_user_2_letter_in_first_name_get_success_response():
    positive_assert("Aa")

def test_create_user_15_letter_in_first_name_get_success_response():
    positive_assert("Aaaaaaaaaaaaaaa")

def test_create_user_1_letter_in_first_name_get_error_response():
    negative_assert_symbol("A")

def test_create_user_16_letter_in_first_name_get_error_response():
    negative_assert_symbol("Aaaaaaaaaaaaaaaa")

def test_create_user_has_space_in_first_name_get_error_response():
    negative_assert_symbol("Aa Aa")

def test_create_user_has_special_symbol_in_first_name_get_error_response():
    negative_assert_symbol("Aa\"Aa")


def test_create_user_has_number_in_first_name_get_error_response():
    negative_assert_symbol("A1a")

def test_create_user_no_first_name_get_error_response():
    user_body = data.user_body.copy()
    user_body.pop("firstName")
    negative_assert_no_firstname(user_body)

def test_create_user_empty_first_name_get_error_response():
    user_body = get_user_body("")
    negative_assert_no_firstname(user_body)

def test_create_user_number_type_first_name_get_error_response():
    user_body = get_user_body(12)

    response = sender_stand_request.post_new_user(user_body)

    assert response.status_code == 400