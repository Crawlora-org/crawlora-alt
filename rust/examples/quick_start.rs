use crawlora_alt::{AltSearchParams, Client, ModelAltSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .alt
        .search(AltSearchParams {
            q: Some("Jordan".to_owned()),
            per_page: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelAltSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
