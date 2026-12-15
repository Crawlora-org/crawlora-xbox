use crawlora_xbox::{Client, ModelXboxSearchResponseDoc, XboxSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .xbox
        .search(XboxSearchParams {
            query: Some("Forza".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelXboxSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
