import 'package:flutter_test/flutter_test.dart';
import 'package:dog_breed_app/main.dart';

void main() {
  testWidgets('App loads', (WidgetTester tester) async {
    await tester.pumpWidget(const DogBreedApp());
    expect(find.text('Dog Breed Classifier'), findsOneWidget);
  });
}