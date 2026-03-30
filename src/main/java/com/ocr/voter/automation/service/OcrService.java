package com.ocr.voter.automation.service;

import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

@Service
public class OcrService {

	public String runOCR() {
		try {
			String response = new RestTemplate().getForObject("http://localhost:5000/process", String.class);

			// ✅ SAME OUTPUT
			System.out.println("\n🔥 FINAL OUTPUT:\n" + response);

			return response;

		} catch (Exception e) {
			return "❌ ERROR: " + e.getMessage();
		}
	}
}