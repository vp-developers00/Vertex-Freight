<?php
/**
 * Fallback template for posts, archives and search.
 *
 * @package Vertex_Freight
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
get_header();
?>
<section class="page-hero"><div class="wrap">
	<h1><?php
	if ( is_singular() ) {
		single_post_title();
	} elseif ( is_search() ) {
		/* translators: %s: search query. */
		printf( esc_html__( 'Search results for "%s"', 'vertex-freight' ), esc_html( get_search_query() ) );
	} elseif ( is_archive() ) {
		the_archive_title();
	} else {
		esc_html_e( 'News and updates', 'vertex-freight' );
	}
	?></h1>
</div></section>
<section class="entry"><div class="wrap"><div class="prose">
<?php if ( have_posts() ) : ?>
	<?php if ( is_singular() ) : ?>
		<?php while ( have_posts() ) : the_post(); ?>
			<article <?php post_class(); ?>><?php the_content(); ?></article>
		<?php endwhile; ?>
	<?php else : ?>
		<ul class="post-list">
		<?php while ( have_posts() ) : the_post(); ?>
			<li <?php post_class(); ?>>
				<h2><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h2>
				<p class="small"><?php echo esc_html( get_the_date() ); ?></p>
				<?php the_excerpt(); ?>
			</li>
		<?php endwhile; ?>
		</ul>
		<?php the_posts_pagination(); ?>
	<?php endif; ?>
<?php else : ?>
	<p><?php esc_html_e( 'Nothing found.', 'vertex-freight' ); ?></p>
<?php endif; ?>
</div></div></section>
<?php
get_footer();
