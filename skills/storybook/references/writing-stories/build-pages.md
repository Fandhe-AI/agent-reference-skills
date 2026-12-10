# Build Pages with Storybook

Patterns for writing stories for full page-level components that may include connected containers, routing, and external data dependencies.

## Overview / Signature

Two primary strategies:

| Strategy | Trade-off |
|----------|-----------|
| **Pure presentational pages** | Easiest to story; may require app restructuring |
| **Context provider pattern** | Injects mock containers via React context; no restructuring needed |

## Usage

### Args composition from sub-component stories

```typescript
import * as PageLayout from './PageLayout.stories';
import * as DocumentHeader from './DocumentHeader.stories';
import * as DocumentList from './DocumentList.stories';

export const Simple: Story = {
  args: {
    user: PageLayout.Simple.args.user,
    document: DocumentHeader.Simple.args.document,
    subdocuments: DocumentList.Simple.args.documents,
  },
};
```

### Context provider pattern — inject mock containers

```typescript
// ProfilePageContext.js
import { createContext } from 'react';
const ProfilePageContext = createContext();
export default ProfilePageContext;
```

```typescript
// ProfilePage.js
export const ProfilePage = ({ name, userId }) => {
  const { UserPostsContainer, UserFriendsContainer } = useContext(ProfilePageContext);
  return (
    <div>
      <h1>{name}</h1>
      <UserPostsContainer userId={userId} />
      <UserFriendsContainer userId={userId} />
    </div>
  );
};
```

```typescript
// ProfilePage.stories.js
const context = {
  UserPostsContainer({ userId }) {
    return <UserPosts {...UserPostsProps} />;
  },
  UserFriendsContainer: UserFriendsNormal,
};

export const Normal = {
  render: () => (
    <ProfilePageContext.Provider value={context}>
      <ProfilePage {...ProfilePageProps} />
    </ProfilePageContext.Provider>
  ),
};
```

```typescript
// Real app usage — provide real containers
const context = { UserPostsContainer, UserFriendsContainer };

export const AppProfilePage = () => (
  <ProfilePageContext.Provider value={context}>
    <ProfilePageContainer />
  </ProfilePageContext.Provider>
);
```

### Global containers via decorator

With CSF 4, story files import your preview file, so the preview can't borrow a mock from a story: that would be a circular import. Export the mock from its own module instead.

```tsx
// .storybook/preview.tsx
import * as React from 'react';

// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
import { definePreview } from '@storybook/your-framework';

// 👇 Import a mock component, not a story: stories import this preview file, so importing one here is a circular import
import { NavigationMock } from '../components/NavigationMock';
import GlobalContainerContext from '../components/lib/GlobalContainerContext';

const context = {
  NavigationContainer: NavigationMock,
};

const AppDecorator = (storyFn) => {
  return (
    <GlobalContainerContext.Provider value={context}>{storyFn()}</GlobalContainerContext.Provider>
  );
};

export default definePreview({
  addons: [/* ... */],
  decorators: [AppDecorator],
});
```

## Notes

- Source: https://storybook.js.org/docs/writing-stories/build-pages-with-storybook (storybookjs/storybook tag v11.0.3, `docs/writing-stories/build-pages-with-storybook.mdx`, retrieved 2026-12-10). v11 changed the global container decorator example to CSF 4 (`definePreview`) with a mock imported from its own module instead of a story.
- Prefer pure presentational pages when possible — stories become straightforward and args align well with Controls.
- The context provider pattern lets you swap real containers for presentational mocks without changing the component.
- For network requests and module mocking, see [Mocking Network Requests](./mocking-network-requests.md) and [Mocking Modules](./mocking-modules.md).

## Related

- [Args](./args.md)
- [Decorators](./decorators.md)
- [Mocking Providers](./mocking-providers.md)
- [Mocking Modules](./mocking-modules.md)
- [Mocking Network Requests](./mocking-network-requests.md)
