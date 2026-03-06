export class FashionMotionClient {
    private apiKey: string;
    private baseUrl: string;

    constructor(apiKey: string, baseUrl: string = "https://api.fashionmotion.ai") {
        this.apiKey = apiKey;
        this.baseUrl = baseUrl;
    }

    async generateVideos(collectionUrl: string): Promise<any> {
        const response = await fetch(`${this.baseUrl}/api/v1/generate`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${this.apiKey}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ collection_url: collectionUrl })
        });
        return response.json();
    }
}
