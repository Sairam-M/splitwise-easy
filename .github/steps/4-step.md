## Step 4: Your first endpoint

<!-- Kind of why (for authors): Under the hood: everything in a URL arrives as text, type hints make FastAPI convert and check it, and every answer carries a status code -->

Your health check says ok, and it's pushed. Back in the group chat:

> **Meera:** So is it an app yet? Can I look up what I owe without bugging anyone? 😅
>
> **Arjun:** Not yet. Right now it only knows `/health`. The splitting lives in `app/splitting.py`, and only my script uses it.
>
> **Priya:** The script gets its numbers from the command line, `30000 5`. How would a URL carry them?
>
> **Arjun:** Same way every search URL does. Have a look 👇

### ⌨️ Activity: read a URL

1. Search for `goa villa` on any search engine. Click into the address bar to see the full address. Somewhere in it is `?q=goa+villa` (`+` stands for a space). You'll likely see more `name=value` pairs after it, joined by `&`.

1. Change the words after `q=` and press Enter. The page searches for your new words.

### 📖 Theory: query parameters

The part of a URL after `?` is the **query string**. Each `name=value` pair in it is a **query parameter**, an input sent along with the request. So the URL for the villa could be:

```
/split?amount=30000&people=5
```

In FastAPI, each parameter of your endpoint function becomes a query parameter with the same name.

### ⌨️ Activity: add `/split`

1. In `app/main.py`, import Arjun's `share` at the top.

    ```python
    from app.splitting import share
    ```

1. Below `health()`, add the endpoint.

    ```python
    @app.get("/split")
    def split(amount, people):
        """Splits one expense equally between people."""
        return {"share": share(amount, people)}
    ```

1. Start the server and open http://127.0.0.1:8000/split?amount=30000&people=5.

You get `Internal Server Error`. Look at the server's terminal: a long error ending in `TypeError: unsupported operand type(s) for /: 'str' and 'str'`.

> **Priya:** Strings? But you typed numbers!
>
> **Arjun:** Everything in a URL is text, `"30000"` included. My script has the same problem with the command line. Look at how it reads its inputs.

1. Open `scripts/split.py` and find the line with `float(...)` and `int(...)`. That's where the script converts the text into numbers by hand.

### 📖 Theory: type hints

FastAPI can do that conversion for you. Write the type next to each parameter, like `people: int`. This is called a **type hint**. FastAPI reads it, converts the text from the URL into that type, and only then calls your function.

1. Add type hints to `split()`: the same types the script uses.

1. Refresh the villa URL. You get `{"share":6000.0}`. Try the parasailing too, `amount=3600&people=3`: ₹1,200 each, same as in step 3.

> **Arjun:** ₹6,000, same as my script 🙌 Same function, now behind a URL.
>
> **Meera:** Can I open that link on my phone?
>
> **Arjun:** Not yet, it only runs on a laptop for now. Soon! But before anyone else uses it, think about what we'll all type wrong 😄

### ⌨️ Activity: break it on purpose

Try the mistakes the friends are bound to make, and watch the server's terminal after each one.

1. A missing number: http://127.0.0.1:8000/split?amount=30000
1. Words instead of a number: http://127.0.0.1:8000/split?amount=30000&people=five
1. Kabir's joke that Rohan only half came: http://127.0.0.1:8000/split?amount=30000&people=2.5
1. And a URL that doesn't exist, from step 3: http://127.0.0.1:8000/hello

The three broken links come back with a `"detail"` list instead of a share. Look for `"msg"` in it: it says what's wrong, like `Field required` or `Input should be a valid integer`. If the half-Rohan one gives you a share, check your type for `people` against the script.

> **Meera:** Every line in that terminal has a number. 200, 500, 422, 404… what are they?
>
> **Arjun:** That's the **status code**. Every answer carries one, so whatever sent the request knows how it went without reading the text.

### 📖 Theory: status codes

You've now seen four:

| Code | Meaning | When you saw it |
| --- | --- | --- |
| `200 OK` | It worked | The villa and parasailing splits |
| `404 Not Found` | No endpoint at that URL | `/hello` |
| `422 Unprocessable Content` | The URL is right, but the inputs aren't | Your broken links |
| `500 Internal Server Error` | The server's own code crashed | `split()` before the type hints |

The 422s came from FastAPI, not from your code. Because of your type hints, it checked the inputs *before* calling `split()` and refused anything that wasn't the right type. Your function only ever sees inputs of the right type. A 500 is different: the request was fine, but your code crashed (the `TypeError` inside `share()`). Nothing in your code handled that error, so the server answered with a generic 500. Later in the course, your code will handle errors like that itself and give a more helpful answer.

1. Open http://127.0.0.1:8000/docs and open `GET /split`. Both inputs are listed as required, with their types. Under **Responses** you'll see `200` and `422`. FastAPI worked all of that out from your function.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_04_app.py tests/test_step_04_why.py
    ```

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Split a bill over GET /split"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 5.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`NameError: name 'share' is not defined`:** the import is missing at the top of `app/main.py`.
- **`/split` gives `{"detail":"Not Found"}`:** check the path in `@app.get("/split")`, and that you saved the file.
- **Still `Internal Server Error` after adding hints:** a parameter is missing its hint, so it still arrives as text. Each one is written `name: type`.
- **Which types?** Look at `float(...)` and `int(...)` in `scripts/split.py`. Each one becomes a type hint.
- **`people=2.5` still gives a share:** `people` has the wrong type hint.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%204%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
