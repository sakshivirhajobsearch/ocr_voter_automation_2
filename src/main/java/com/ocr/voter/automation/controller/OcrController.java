package com.ocr.voter.automation.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import com.ocr.voter.automation.service.OcrService;

@RestController
public class OcrController {

	private final OcrService service;

	public OcrController(OcrService service) {
		this.service = service;
	}

	@GetMapping("/run")
	public String run() {
		return service.runOCR();
	}
}