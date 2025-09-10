import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-dynamic-page',
  template: `
    <div *ngFor="let s of page?.sections">
      <div>{{ s.type }} - {{ s.props | json }}</div>
    </div>
  `,
})
export class DynamicPageComponent {
  @Input() page: any;
}
