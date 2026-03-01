use argon2::{
    password_hash::{
        rand_core::OsRng,
        PasswordHash, PasswordHasher, PasswordVerifier, SaltString
    },
    Argon2
};
use serde::{Deserialize, Serialize};
use std::io::{self, Read, Write};

#[derive(Serialize, Deserialize)]
struct HashRequest {
    data: String,
}

#[derive(Serialize, Deserialize)]
struct HashResponse {
    hash: String,
}

#[derive(Serialize, Deserialize)]
struct VerifyRequest {
    data: String,
    hash: String,
}

#[derive(Serialize, Deserialize)]
struct VerifyResponse {
    valid: bool,
}

fn handle_hash(req: HashRequest) -> Result<HashResponse, String> {
    let salt = SaltString::generate(&mut OsRng);
    let argon2 = Argon2::default();
    let password_hash = argon2.hash_password(req.data.as_bytes(), &salt)
        .map_err(|e| e.to_string())?
        .to_string();
    Ok(HashResponse { hash: password_hash })
}

fn handle_verify(req: VerifyRequest) -> Result<VerifyResponse, String> {
    let parsed_hash = PasswordHash::new(&req.hash).map_err(|e| e.to_string())?;
    let argon2 = Argon2::default();
    let result = argon2.verify_password(req.data.as_bytes(), &parsed_hash).is_ok();
    Ok(VerifyResponse { valid: result })
}


fn main() -> io::Result<()> {
    let mut buffer = String::new();
    io::stdin().read_to_string(&mut buffer)?;

    let args: Vec<String> = std::env::args().collect();
    if args.len() < 2 {
        return Err(io::Error::new(io::ErrorKind::InvalidInput, "Missing command"));
    }

    let command = &args[1];

    match command.as_str() {
        "hash" => {
            let req: HashRequest = serde_json::from_str(&buffer)?;
            let res = handle_hash(req).map_err(|e| io::Error::new(io::ErrorKind::Other, e))?;
            io::stdout().write_all(serde_json::to_string(&res)?.as_bytes())?;
        }
        "verify" => {
            let req: VerifyRequest = serde_json::from_str(&buffer)?;
            let res = handle_verify(req).map_err(|e| io::Error::new(io::ErrorKind::Other, e))?;
            io::stdout().write_all(serde_json::to_string(&res)?.as_bytes())?;
        }
        _ => return Err(io::Error::new(io::ErrorKind::InvalidInput, "Unknown command")),
    }

    Ok(())
}
