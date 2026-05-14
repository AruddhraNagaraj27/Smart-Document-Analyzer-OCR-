#!/usr/bin/env python3
"""
Batch Testing Script for Smart Document Analyzer
Test the system with sample documents and generate reports
"""

import sys
import os
from pathlib import Path
from generate_samples import generate_all_samples
from main import SmartDocumentAnalyzer
from utils import FileHandler
import json


def main():
    print("\n" + "="*70)
    print("🧪 SMART DOCUMENT ANALYZER - BATCH TESTING")
    print("="*70)
    
    # Step 1: Generate sample images
    print("\n✨ Step 1: Generating sample test images...")
    samples = generate_all_samples()
    
    # Step 2: Analyze samples
    print("\n" + "="*70)
    print("\n📊 Step 2: Analyzing sample documents...")
    print("="*70)
    
    analyzer = SmartDocumentAnalyzer(lang='eng', preprocess=True)
    results = []
    
    for doc_name, doc_path in samples.items():
        print(f"\n🔍 Analyzing {doc_name}...")
        try:
            analysis_result, structured_data = analyzer.analyze_document(
                str(doc_path),
                extract_confidence=True
            )
            
            results.append({
                'document': doc_name,
                'status': '✓ Success',
                'analysis': analysis_result,
                'structured_data': structured_data
            })
            
            # Print quick stats
            lines = len(analysis_result.get('lines', []))
            words = len(analysis_result.get('words', []))
            entities = sum(len(v) for v in structured_data.get('entities', {}).values())
            patterns = sum(len(v) for v in structured_data.get('patterns', {}).values())
            confidence = analysis_result.get('confidence', 0)
            
            print(f"  ✓ Lines: {lines}")
            print(f"  ✓ Words: {words}")
            print(f"  ✓ Entities: {entities}")
            print(f"  ✓ Patterns: {patterns}")
            if confidence:
                print(f"  ✓ Confidence: {confidence:.1f}%")
            
        except Exception as e:
            print(f"  ✗ Error: {str(e)}")
            results.append({
                'document': doc_name,
                'status': f'✗ Error: {str(e)}'
            })
    
    # Step 3: Generate reports
    print("\n" + "="*70)
    print("\n📋 Step 3: Generating test reports...")
    print("="*70)
    
    output_dir = Path('test_results')
    output_dir.mkdir(exist_ok=True)
    file_handler = FileHandler()
    
    for result in results:
        if 'analysis' in result:
            doc_name = result['document']
            doc_dir = output_dir / doc_name
            doc_dir.mkdir(exist_ok=True)
            
            # Save JSON
            json_path = doc_dir / f'{doc_name}_analysis.json'
            file_handler.save_json(
                {
                    'analysis': result['analysis'],
                    'structured_data': result['structured_data']
                },
                str(json_path)
            )
            
            # Save text
            txt_path = doc_dir / f'{doc_name}_text.txt'
            file_handler.save_txt(
                result['analysis']['raw_text'],
                str(txt_path)
            )
            
            # Save enhanced HTML
            html_path = doc_dir / f'{doc_name}_report.html'
            analyzer.save_results(
                result['analysis'],
                result['structured_data'],
                str(doc_dir),
                format='html'
            )
            
            print(f"\n✓ {doc_name} report saved to {doc_dir}/")
    
    # Step 4: Generate summary
    print("\n" + "="*70)
    print("\n📊 Step 4: Generating test summary...")
    print("="*70)
    
    summary = {
        'test_run': 'Smart Document Analyzer Batch Test',
        'total_documents': len(results),
        'successful': len([r for r in results if 'analysis' in r]),
        'failed': len([r for r in results if 'analysis' not in r]),
        'documents': []
    }
    
    for result in results:
        if 'analysis' in result:
            doc_info = {
                'name': result['document'],
                'status': 'success',
                'lines': len(result['analysis'].get('lines', [])),
                'words': len(result['analysis'].get('words', [])),
                'characters': result['analysis'].get('character_count', 0),
                'entities': sum(len(v) for v in result['structured_data'].get('entities', {}).values()),
                'patterns': sum(len(v) for v in result['structured_data'].get('patterns', {}).values()),
                'confidence': result['analysis'].get('confidence', 0)
            }
        else:
            doc_info = {
                'name': result['document'],
                'status': 'failed',
                'error': result['status']
            }
        
        summary['documents'].append(doc_info)
    
    # Save summary
    summary_path = output_dir / 'test_summary.json'
    file_handler.save_json(summary, str(summary_path))
    
    # Print summary
    print("\n" + "="*70)
    print("\n✅ TEST RESULTS SUMMARY")
    print("="*70)
    
    print(f"\n📊 Overall Statistics:")
    print(f"   • Total Documents: {summary['total_documents']}")
    print(f"   • Successful: {summary['successful']}")
    print(f"   • Failed: {summary['failed']}")
    
    print(f"\n📁 Detailed Results:")
    for doc in summary['documents']:
        if doc['status'] == 'success':
            print(f"\n   ✓ {doc['name']}:")
            print(f"     - Lines: {doc['lines']}")
            print(f"     - Words: {doc['words']}")
            print(f"     - Characters: {doc['characters']}")
            print(f"     - Entities found: {doc['entities']}")
            print(f"     - Patterns found: {doc['patterns']}")
            if doc.get('confidence'):
                print(f"     - Confidence: {doc['confidence']:.1f}%")
        else:
            print(f"\n   ✗ {doc['name']}: {doc['error']}")
    
    print(f"\n📁 Reports saved to: {output_dir}/")
    print(f"\n   Files generated:")
    print(f"   • {output_dir}/test_summary.json")
    for doc in summary['documents']:
        if doc['status'] == 'success':
            print(f"   • {output_dir}/{doc['name']}/{doc['name']}_analysis.json")
            print(f"   • {output_dir}/{doc['name']}/{doc['name']}_text.txt")
            print(f"   • {output_dir}/{doc['name']}/{doc['name']}_report.html")
    
    print("\n" + "="*70)
    print("✅ TESTING COMPLETE!")
    print("="*70 + "\n")
    
    return 0


if __name__ == '__main__':
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n❌ Testing interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        sys.exit(1)
