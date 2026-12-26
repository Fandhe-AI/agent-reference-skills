# Unsafe Operations

The `unsafe` keyword lets you bypass Rust's safety guarantees for operations the compiler cannot verify. Minimize unsafe code and carefully document invariants.

## What Requires unsafe

1. Dereferencing raw pointers
2. Calling unsafe functions or methods
3. Accessing or modifying mutable static variables
4. Implementing unsafe traits
5. Reading fields of a `union` (writing a field is safe)

## Raw Pointers

```rust
fn main() {
    let raw: *const u32 = &10;

    unsafe {
        assert!(*raw == 10);
        println!("{}", *raw);
    }
}
```

Raw pointer types: `*const T` (immutable) and `*mut T` (mutable). Creating raw pointers is safe; dereferencing them requires `unsafe`.

## Calling Unsafe Functions

```rust
use std::slice;

fn main() {
    let v = vec![1u32, 2, 3, 4];
    let ptr = v.as_ptr();
    let len = v.len();

    unsafe {
        // Caller must guarantee: ptr is valid, len is correct, alignment is right
        let s: &[u32] = slice::from_raw_parts(ptr, len);
        assert_eq!(v.as_slice(), s);
    }
}
```

## Mutable Static Variables

```rust
static mut COUNTER: u32 = 0;

fn increment() {
    unsafe { COUNTER += 1; }
}

fn main() {
    increment();
    unsafe {
        let value = COUNTER; // copy out: don't take a reference to a `static mut`
        println!("{}", value);
    }
}
```

## FFI — Calling C Functions

```rust
unsafe extern "C" {
    fn abs(input: i32) -> i32;
}

fn main() {
    unsafe {
        println!("{}", abs(-3)); // 3
    }
}
```

Expose Rust functions to C:

```rust
#[unsafe(no_mangle)]
pub extern "C" fn my_rust_fn(x: i32) -> i32 { x * 2 }
```

## Unsafe Traits

```rust
unsafe trait MyUnsafeTrait {
    fn dangerous(&self);
}

struct Foo;

unsafe impl MyUnsafeTrait for Foo {
    fn dangerous(&self) { println!("danger!"); }
}
```

## Union Elements

Adapted (not in the official docs): the official example writes `u.integer` inside the `unsafe` block; the write is moved outside because writing a union field is safe.

```rust
union MyFirstUnion {
    float: f32,
    integer: u32
}

fn main() {
    // Creating an object of a union type doesn't require Unsafe Rust.
    let mut u = MyFirstUnion { float: 123.45 };

    // Reading a union field requires Unsafe Rust.
    unsafe {
        assert_eq!(u.float, 123.45);
        println!("u.float = 123.45, but u.integer = {}", u.integer);
    }

    // Writing a union field is safe.
    u.integer = 42;

    unsafe {
        assert_eq!(u.integer, 42);
        println!("u.integer = 42, but u.float = {}", u.float);
    }
}
```

## Notes

- Rust by Example says accessing and changing union elements is only allowed in unsafe Rust; the Reference (https://doc.rust-lang.org/reference/items/unions.html) states that reads need `unsafe` while writes are safe. This page follows the Reference.
- Prefer safe abstractions: wrap `unsafe` blocks in safe public APIs.
- Undefined behavior in `unsafe` blocks is still undefined — the compiler can miscompile it.
- Use tools like `Miri` (UB detector) and `sanitizers` to verify unsafe code.
- Common safe wrappers: `std::slice::from_raw_parts` → use `&v[..]`; raw pointer arithmetic → use iterators.
- Source: https://doc.rust-lang.org/rust-by-example/unsafe.html (pinned: https://github.com/rust-lang/rust-by-example/blob/dcc14f912bf8790792a2df082eddc82ab2539229/src/unsafe.md and its subsections, rust-by-example@dcc14f9, retrieved 2026-12-26)
- Condensed summary; code examples are abridged or illustrative, not verbatim.

## Related

- [15-scoping-rules.md](./15-scoping-rules.md)
- [20-std-misc.md](./20-std-misc.md)
