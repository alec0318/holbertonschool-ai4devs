fn count_vowels(text: &str) -> usize {
    let mut count = 0;
    for c in text.chars() {
        match c.to_ascii_lowercase() {
            'a' | 'e' | 'i' | 'o' | 'u' => count += 1,
            _ => {}
        }
    }
    count
}

fn main() {
    let word = "Holberton School";
    let total = count_vowels(word);
    println!("{} has {} vowels", word, total);

    assert_eq!(total, 5);
    assert_eq!(count_vowels("AEIOU"), 5);
    assert_eq!(count_vowels("rhythm"), 0);
}
