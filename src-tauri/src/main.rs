#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

#[tauri::command]
async fn save_file(name: String, data: Vec<u8>) -> Result<bool, String> {
    let Some(file) = rfd::AsyncFileDialog::new().set_file_name(name).save_file().await else {
        return Ok(false);
    };
    file.write(&data).await.map_err(|e| e.to_string())?;
    Ok(true)
}

/// Arquivo aberto por duplo clique (Windows e Linux).
#[tauri::command]
fn startup_file() -> Option<(String, Vec<u8>)> {
    let path = std::path::PathBuf::from(std::env::args_os().nth(1)?);
    let ext = path.extension()?.to_str()?.to_lowercase();
    if !["osk", "zip", "ossproj"].contains(&ext.as_str()) {
        return None;
    }
    Some((path.file_name()?.to_str()?.into(), std::fs::read(&path).ok()?))
}

fn main() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![save_file, startup_file])
        .run(tauri::generate_context!())
        .expect("falha ao iniciar");
}
