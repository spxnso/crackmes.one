Here’s a cleaner, more natural rewrite of your write-up — keeping all your original structure, tone, and **every image** exactly where it was:

---

# vprwv’s Random User and Password Protected Console App — Solution

**CrackMe ID:** vprwv-ezcrackme
**Source:** [https://crackmes.one/crackme/68e54bb82d267f28f69b740f](https://crackmes.one/crackme/68e54bb82d267f28f69b740f)
**Author:** vprwv
**Platform:** Windows
**Arch:** x86_64
**Difficulty:** 1.0
**SHA256:** B4D8739F662E8F9FF597F115DDE9BB947E86496AFDBBEE699FE97D612B286B15
**Date solved:** 2025-10-12

---

<div align="center">
<img src="./assets/overview.png" alt="overview" width="1000"/>
</div>

---

## Summary

This small console program asks for a username and password.
The protection is very light — the validation logic is stored directly inside the binary and can be analyzed or patched using basic static or dynamic techniques.

---

## Tools used

* IDA Pro 9.0

---

Before diving into reverse engineering, start by simply running the program to understand its behavior:

```bash
.\bin\ezcrackme.exe
```

![Input name](./assets/input-name.png)

Try entering anything and see what happens.

![alt text](./assets/exit.png)

As expected, it immediately exits.

---

## 1) Static analysis

Let’s begin with a quick check using `strings` to look for hardcoded data:

```bash
strings bin/ezcrackme.exe
```

No useful credentials show up — which makes sense.
The program generates random usernames and passwords at runtime, so there are no static values to extract.
Still, static analysis helps us locate the validation logic.

Search for something like `"Access granted. Welcome,"`.
That’s the success message, probably concatenated with the entered username — e.g.
`Access granted. Welcome, spxnso`.

Let’s open the binary in **IDA Pro**.

![IDA preview](./assets/ida-preview.png)

Looks overwhelming? Don’t worry — we’ll focus only on what matters.

Generate pseudocode (C-like output) for easier reading:
Go to **View → Open subviews → Pseudocode**, or just press **F5**.

![IDA pseudocode generation](./assets/ida-pseudocode.png)

You should now see code similar to:

```c
// attributes: thunk
__int64 start()
{
  return start_0();
}
```

That’s the program’s entry point. It doesn’t contain the validation logic itself, but it’s where execution begins.

For small, simple binaries, following the call graph from here works fine.
For more complex or obfuscated binaries, that approach can waste time — so let’s take a faster route.

Open the **Strings** subview (**Shift + F12**) to look at all referenced strings.

![IDA string preview](./assets/string-preview.png)

Scan through them — we’re looking for anything related to access, validation, or user input.
Search for `"Access granted"` (Ctrl + F) to find where it’s referenced.

During the search, you might come across something like this:

![IDA password charset](./assets/string-charset.png)

This confirms our assumption — both username and password are randomly generated from character sets.
But we can still bypass this logic easily.

Return to the `"Access granted"` string, double-click it, and open its reference function.
IDA should now display a **call graph**:

![Call graph](./assets/callgraphh.png)

Notice the two branches: one large block ending with a `jz` (jump if zero) instruction.
That’s our conditional check — the “if” controlling whether access is granted.

---

## 2) Simple patching method

We can patch this in seconds.

1. Locate the `jz` instruction.
2. Replace it with an unconditional `jmp`, forcing the program to always take the success path.
3. Apply and save the patch.

Now rerun the program — enter any username and password — and you’ll be granted access.

You could also:

* Patch the validation function to always return `true`, or
* Modify the random generation logic to use fixed strings instead.

Either way, the result is the same.

---

## Final words

This was an easy CrackMe (difficulty 1.0) focused on basic binary analysis and simple logic patching.
I’ll likely write the next few writeups in French — time is short, and the excitement to keep learning is real.

I won’t include the patched binary or IDA comparison files here since the crack is straightforward to reproduce.

---
