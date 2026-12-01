use std::fs; 
use std::collections::HashMap;


fn main() {
    let input = fs::read_to_string("inputs/day01.txt").expect("Could not read input file");

    let mut counter: HashMap<i64, usize> = HashMap::new();

    for line in input.lines() {
        let value: i64 = line.trim().parse().expect("Expected an integer");

        let count: &mut usize = counter.entry(value).or_insert(0); 
        *count += 1; 
    }

    // value, counter

    let mut ranked: Vec<(i64, usize)> = counter.into_iter().collect();

    ranked.sort_by(|a, b| a.1.cmp(&b.1));

    let mut result: i64 = 1; 

    for entry in &ranked[..3] {
        result *= entry.0; 
    }
    println!("{result}");


}
