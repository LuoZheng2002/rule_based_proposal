use indexmap::IndexMap;
use serde::{Deserialize, Serialize};
use std::{collections::HashMap, io::{self, Write}};

#[derive(Debug, Serialize, Deserialize)]
pub struct CnfEntry {
    pub name: String,
    pub pattern: Vec<Vec<String>>,
    pub response: String,
}

pub struct CnfEntryStatistics {
    pub name: String,
    pub total_pattern_count: usize,
    pub matched_pattern_count: usize,
    pub match_level: f32,
}

fn main() {
    let cnf_file_path = "cnf.json";
    println!("Loading configuration from {}", cnf_file_path);
    let cnf_content =
        std::fs::read_to_string(cnf_file_path).expect("Failed to read configuration file");
    let cnf_json = serde_json::from_str::<Vec<CnfEntry>>(&cnf_content)
        .expect("Failed to parse configuration file");
    let cnf_json: HashMap<String, CnfEntry> = cnf_json
        .into_iter()
        .map(|entry| (entry.name.clone(), entry))
        .collect();
    loop {
        print!("[USER]: ");
        io::stdout().flush().unwrap();
        let mut input = String::new();
        io::stdin()
            .read_line(&mut input)
            .expect("Failed to read line");
        print!("[ASSISTANT]: ");
        let mut name_to_match_level: IndexMap<String, f32> = IndexMap::new();
        for (name, entry) in &cnf_json {
            let mut matched_pattern_count = 0;
            for pattern in &entry.pattern {
                for p in pattern {
                    if input.contains(p) {
                        matched_pattern_count += 1;
                        break;
                    }
                }
            }
            let match_level =
                matched_pattern_count as f32 / entry.pattern.len() as f32;
            name_to_match_level.insert(name.clone(), match_level);
        }
        // sort by match level descending
        name_to_match_level.sort_by(|_, a, _, b| b.partial_cmp(a).unwrap());
        let (_, &best_match_level) =
            name_to_match_level.iter().next().unwrap();
        let max_displays = 5;
        let threshold = if best_match_level == 1.0 {
            1.0 - f32::EPSILON
        } else {
            0.0
        };
        for (i, (name, &match_level)) in
            name_to_match_level.iter().enumerate()
        {
            if i >= max_displays || match_level <= threshold {
                break;
            }
            let entry = &cnf_json[name];
            println!(
                "(match level: {}) {}", match_level, entry.response
            );
        }
        // todo: implement pattern matching and response generation
    }
}

// fn get_heads_and_legs(text: &str) -> Option<(i32, i32)> {
//     let words: Vec<&str> = text.split_whitespace().collect();
//     let heads_index = words.iter().position(|w| w.contains("heads"))?;
//     let legs_index = words.iter().position(|w| w.contains("legs"))?;
//     let heads: i32 = words[heads_index - 1].parse().ok()?;
//     let legs: i32 = words[legs_index - 1].parse().ok()?;
//     Some((heads, legs))
// }
