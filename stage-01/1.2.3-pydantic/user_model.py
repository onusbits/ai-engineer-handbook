# Topic: 1.2.3 Pydantic
# Run: uv run stage-01/1.2.3-pydantic/user_model.py
# Use case: check data coming from a signup form or an LLM JSON reply
from pydantic import BaseModel, Field, ValidationError


class Signup(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18, le=100)  # between 18 and 100
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[a-z]+$")
    city: str = "Chennai"  # default value


def main() -> None:
    # Good data: "25" (text) is converted to the number 25 automatically
    user = Signup(name="Ravi", age="25", email="ravi@example.com")
    print(user)
    print(user.model_dump())  # back to a normal dict

    # Bad data: Pydantic collects every problem
    try:
        Signup(name="R", age=10, email="not-an-email")
    except ValidationError as error:
        for problem in error.errors():
            print(problem["loc"][0], "->", problem["msg"])


if __name__ == "__main__":
    main()
